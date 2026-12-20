from unittest.mock import Mock

import pytest

import colab_transfer
import colab_transfer.google_drive as google_drive_module


def test_mount_google_drive(monkeypatch):
    drive = Mock()
    monkeypatch.setattr(google_drive_module, 'drive', drive)

    colab_transfer.mount_google_drive()

    drive.mount.assert_called_once_with('/content/drive/')


def test_mount_google_drive_requires_colab(monkeypatch):
    monkeypatch.setattr(google_drive_module, 'drive', None)

    with pytest.raises(RuntimeError, match='session of Colaboratory'):
        colab_transfer.mount_google_drive()


def test_mount_google_drive_preserves_mount_error(monkeypatch):
    drive = Mock()
    drive.mount.side_effect = OSError('mount failed')
    monkeypatch.setattr(google_drive_module, 'drive', drive)

    with pytest.raises(RuntimeError, match='mount failed') as exc_info:
        colab_transfer.mount_google_drive()

    assert isinstance(exc_info.value.__cause__, OSError)


def test_is_google_drive_mounted(tmp_path, monkeypatch):
    monkeypatch.setattr(
        google_drive_module,
        'get_path_to_root_of_google_drive',
        lambda: str(tmp_path),
    )

    assert colab_transfer.is_google_drive_mounted()


def test_is_google_drive_mounted_returns_false_for_missing_path(tmp_path, monkeypatch):
    monkeypatch.setattr(
        google_drive_module,
        'get_path_to_root_of_google_drive',
        lambda: str(tmp_path / 'missing'),
    )

    assert not colab_transfer.is_google_drive_mounted()
