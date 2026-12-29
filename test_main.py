"""Unit tests for Turion (main.py)."""

from pathlib import Path
import pytest

from main import (
    get_category,
    main,
    organize_directory,
    resolve_unique_path,
)


def test_get_category_known_extensions():
    assert get_category(".png") == "Images"
    assert get_category(".PDF") == "Documents"
    assert get_category(".xlsx") == "Spreadsheets"
    assert get_category(".pptx") == "Presentations"
    assert get_category(".mp3") == "Audio"
    assert get_category(".mp4") == "Video"
    assert get_category(".zip") == "Archives"
    assert get_category(".py") == "Code"


def test_get_category_unknown_extension():
    assert get_category(".xyz") == "Others"
    assert get_category("") == "Others"


def test_resolve_unique_path_no_collision(tmp_path: Path):
    target = tmp_path / "photo.png"
    assert resolve_unique_path(target) == target


def test_resolve_unique_path_with_collision(tmp_path: Path):
    existing = tmp_path / "photo.png"
    existing.write_text("first")
    assert resolve_unique_path(existing) == tmp_path / "photo_1.png"

    existing_1 = tmp_path / "photo_1.png"
    existing_1.write_text("second")
    assert resolve_unique_path(existing) == tmp_path / "photo_2.png"


def test_organize_directory_dry_run(tmp_path: Path):
    sample = tmp_path / "notes.txt"
    sample.write_text("hello")

    actions = organize_directory(tmp_path, dry_run=True)
    assert len(actions) == 1
    assert sample.exists()
    assert not (tmp_path / "Documents" / "notes.txt").exists()


def test_organize_directory_moves_and_avoids_overwrite(tmp_path: Path):
    docs_dir = tmp_path / "Documents"
    docs_dir.mkdir()
    (docs_dir / "report.pdf").write_text("old")

    incoming = tmp_path / "report.pdf"
    incoming.write_text("new")

    actions = organize_directory(tmp_path, dry_run=False)
    assert len(actions) == 1
    assert not incoming.exists()
    assert (docs_dir / "report.pdf").read_text() == "old"
    assert (docs_dir / "report_1.pdf").read_text() == "new"


def test_organize_directory_skips_hidden_by_default(tmp_path: Path):
    hidden = tmp_path / ".env"
    hidden.write_text("SECRET=1")

    actions = organize_directory(tmp_path, include_hidden=False)
    assert actions == []
    assert hidden.exists()

    actions_with_hidden = organize_directory(tmp_path, include_hidden=True)
    assert len(actions_with_hidden) == 1
    assert (tmp_path / "Others" / ".env").exists()


def test_organize_directory_invalid_path(tmp_path: Path):
    with pytest.raises(NotADirectoryError):
        organize_directory(tmp_path / "does_not_exist")


def test_cli_main_dry_run(tmp_path: Path, capsys):
    (tmp_path / "script.py").write_text("print('hi')")
    exit_code = main([str(tmp_path), "--dry-run"])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "[DRY RUN] Would move: script.py -> Code" in captured.out
    assert (tmp_path / "script.py").exists()
