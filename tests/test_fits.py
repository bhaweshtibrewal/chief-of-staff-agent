"""Tests for fits.py: the sum, the cheapest move and the hard inputs. Standard library only."""
import contextlib
import importlib.util
import io
import os
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("fits", ROOT / "skills/chief-of-staff-agent/scripts/fits.py")
fits = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fits)
HEAD = "item,minutes,due,breaks,who\n"


def run(text, *extra):
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "t.csv")
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        out, err, code = io.StringIO(), io.StringIO(), 0
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = fits.main([path, "--hours", "4", "--today", "2026-03-10", *extra])
            except SystemExit as stop:
                code = stop.code
        return code, out.getvalue(), err.getvalue()


def test_example_file():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert fits.main([str(ROOT / "examples/tasks.csv"), "--hours", "4", "--busy", "2026-03-11=2", "--today", "2026-03-10"]) == 0
    text = out.getvalue()
    for part in ("BREAKS    Fri 2026-03-13: 16h15 due by then, 14h00 free. 2h15 too much", "MOVE      Newsletter", "NO DATE   Update the terms",
                 "STOP      Try the new note app", "1 item(s) belong to somebody else"):
        assert part in text, part


def test_empty_header_only_and_missing_column():
    assert run("")[0] == 2 and "empty" in run("")[2]
    code, out, _ = run(HEAD)
    assert code == 0 and "0 items" in out and "FITS" not in out
    code, _, err = run("item,due\nx,2026-03-10\n")
    assert code == 2 and "minutes, breaks" in err


def test_one_row_that_fits():
    code, out, _ = run(HEAD + "Proposal,2h,2026-03-10,money,me\n")
    assert code == 0 and "FITS" in out and "TODAY 1   Proposal 2h00" in out and "TIGHT" not in out


def test_comma_and_quote_in_a_field():
    assert 'Quote for "B, Inc"' in run(HEAD + '"Quote for ""B, Inc""",30,2026-03-10,money,me\n')[1]


def test_time_styles():
    assert [fits.minutes(x) for x in ("90", "1,234.50", "2h", "1.5h", "1h30", "45 min", "soon", "")] == [90, 1234.5, 120, 90, 90, 45, None, None]


def test_unreadable_rows_are_counted_out_loud():
    code, out, _ = run(HEAD + "A,2h,12/03/2026,money,me\nB,a while,2026-03-12,money,me\nC,1h,2026-03-12,maybe,me\n")
    assert code == 0 and out.count("NOT READ  line") == 3 and "real load is higher" in out


def test_past_due_and_weekend():
    code, out, _ = run(HEAD + "A,5h,2026-03-09,law,me\n")
    assert "PAST DUE" in out and "BREAKS    Tue 2026-03-10: 5h00 due by then, 4h00 free" in out and "Nothing cheaper is left" in out
    assert "BREAKS    Sun 2026-03-15" in run(HEAD + "A,17h,2026-03-15,law,me\n")[1]


def test_moves_the_cheapest_that_is_enough():
    rows = "Tax,3h,2026-03-10,law,me\nBlog,3h,2026-03-10,annoys,me\nPost,1h,2026-03-10,annoys,me\n"
    out = run(HEAD + rows)[1]
    assert "MOVE      Blog" in out and "MOVE      Post" not in out and "MOVE      Tax" not in out


def test_long_item_with_no_free_day_ends():
    code, out, _ = run(HEAD + "Big,400h,2026-03-20,money,me\n", "--busy", "2026-03-10=0")
    assert code == 0 and "MOVE      Big" in out


def test_busy_hours_out_of_range_stop_with_a_message():
    # Negative busy hours were the only way to reach an empty list in choose_moves (a crash, not a message).
    for value in ("-3", "20"):
        code, _, err = run(HEAD + "A,1h,2026-03-10,law,me\n", "--busy", f"2026-03-10={value}")
        assert code == 2 and "--busy" in err, (value, code, err)


def test_minutes_above_59_are_not_read():
    assert fits.minutes("1h60") is None and fits.minutes("1h59") == 119
    code, out, _ = run(HEAD + "A,1h60,2026-03-10,law,me\n")
    assert "NOT READ  line 2 A" in out


def test_unknown_weekend_day_stops_and_empty_means_none():
    code, _, err = run(HEAD + "A,1h,2026-03-10,law,me\n", "--weekend", "saturday,xyz")
    assert code == 2 and "xyz" in err
    for value in ("", "none"):
        assert "FITS" in run(HEAD + "A,17h,2026-03-15,law,me\n", "--weekend", value)[1], value


def test_undated_annoys_still_gets_a_place():
    out = run(HEAD + "Redesign homepage,8h,,annoys,me\n")[1]
    assert "NO DATE   Redesign homepage" in out


def test_me_names_count_against_your_hours():
    rows = "VAT,3h,2026-03-10,law,founder\nLogo,1h,2026-03-10,annoys,designer\n"
    code, out, _ = run(HEAD + rows, "--me", "founder,Asha")
    assert code == 0 and "1 items, 3h00" in out and "1 item(s) belong to somebody else" in out


def test_move_names_who_waits():
    rows = "Slides,4h,2026-03-10,annoys,me,organiser\nTax,3h,2026-03-10,law,me,\n"
    out = run("item,minutes,due,breaks,who,waits\n" + rows)[1]
    assert "MOVE      Slides" in out and "Ask organiser" in out
