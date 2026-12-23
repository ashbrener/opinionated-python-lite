from __future__ import annotations

from pathlib import Path

from conftest import TidyNames


def names_in(folder: Path) -> list[str]:
    return sorted(path.name for path in folder.iterdir())


def test_without_apply_it_shows_the_plan_and_changes_nothing(tidy_names: TidyNames, tmp_path: Path) -> None:
    (tmp_path / "My File.txt").touch()
    done = tidy_names(tmp_path)
    assert done.returncode == 1
    assert "My File.txt -> my-file.txt" in done.stdout
    assert names_in(tmp_path) == ["My File.txt"]


def test_apply_renames_and_keeps_the_contents(tidy_names: TidyNames, tmp_path: Path) -> None:
    (tmp_path / "My File.txt").write_text("hello")
    assert tidy_names(tmp_path, "--apply").returncode == 0
    assert names_in(tmp_path) == ["my-file.txt"]
    assert (tmp_path / "my-file.txt").read_text() == "hello"


def test_applying_twice_does_no_harm(tidy_names: TidyNames, tmp_path: Path) -> None:
    (tmp_path / "My File.txt").touch()
    tidy_names(tmp_path, "--apply")
    done = tidy_names(tmp_path, "--apply")
    assert (done.returncode, done.stdout) == (0, "")
    assert names_in(tmp_path) == ["my-file.txt"]


def test_a_tidy_folder_needs_nothing(tidy_names: TidyNames, tmp_path: Path) -> None:
    (tmp_path / "my-file.txt").touch()
    done = tidy_names(tmp_path)
    assert (done.returncode, done.stdout) == (0, "")


def test_two_files_with_the_same_tidy_name_are_refused(tidy_names: TidyNames, tmp_path: Path) -> None:
    (tmp_path / "My File.txt").touch()
    (tmp_path / "my_file.txt").touch()
    done = tidy_names(tmp_path, "--apply")
    assert done.returncode == 2
    assert "would both be called my-file.txt" in done.stderr
    assert names_in(tmp_path) == ["My File.txt", "my_file.txt"]


def test_a_file_cannot_take_a_folder_name(tidy_names: TidyNames, tmp_path: Path) -> None:
    (tmp_path / "my_notes").touch()
    (tmp_path / "My-Notes").mkdir()
    done = tidy_names(tmp_path, "--apply")
    assert done.returncode == 2
    assert names_in(tmp_path) == ["My-Notes", "my_notes"]


def test_hidden_files_and_folders_keep_their_names(tidy_names: TidyNames, tmp_path: Path) -> None:
    (tmp_path / ".My_Settings").touch()
    (tmp_path / "My Folder").mkdir()
    assert tidy_names(tmp_path, "--apply").returncode == 0
    assert names_in(tmp_path) == [".My_Settings", "My Folder"]


def test_a_missing_folder_is_one_clear_line(tidy_names: TidyNames, tmp_path: Path) -> None:
    done = tidy_names(tmp_path / "nowhere")
    assert done.returncode == 2
    assert "is not a folder" in done.stderr
    assert "Traceback" not in done.stderr
