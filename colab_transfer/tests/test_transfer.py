import shutil
from unittest.mock import Mock

import pytest

import colab_transfer
import colab_transfer.transfer as transfer_module


@pytest.fixture
def input_folder(tmp_path):
    input_folder = tmp_path / 'input'
    inner_input_folder = input_folder / 'inner_folder'
    deeper_input_folder = input_folder / 'second_inner_folder' / 'deeper_folder'

    inner_input_folder.mkdir(parents=True)
    deeper_input_folder.mkdir(parents=True)

    (input_folder / 'dummy_file.txt').touch()
    (inner_input_folder / 'inner_dummy_file.txt').touch()
    (deeper_input_folder / 'deep_inner_dummy_file.txt').touch()

    return input_folder


def test_copy_file(input_folder, tmp_path):
    output_folder = tmp_path / 'output'

    colab_transfer.copy_file(
        file_name='dummy_file.txt',
        source=input_folder,
        destination=output_folder,
    )

    assert (output_folder / 'dummy_file.txt').is_file()


def test_copy_folder(input_folder, tmp_path):
    output_folder = tmp_path / 'output'

    colab_transfer.copy_folder(
        folder_name='inner_folder',
        source=input_folder,
        destination=output_folder,
    )

    assert (output_folder / 'inner_folder' / 'inner_dummy_file.txt').is_file()


def test_copy_folder_structure(input_folder, tmp_path):
    output_folder = tmp_path / 'output'

    colab_transfer.copy_folder_structure(
        source=input_folder,
        destination=output_folder,
    )

    for relative_path in [
        'dummy_file.txt',
        'inner_folder/inner_dummy_file.txt',
        'second_inner_folder/deeper_folder/deep_inner_dummy_file.txt',
    ]:
        assert (output_folder / relative_path).is_file()


def test_copy_folder_structure_uses_filesystem_types(input_folder, tmp_path):
    extensionless_file = input_folder / 'README'
    extensionless_file.touch()

    dotted_folder = input_folder / 'folder.with.dot'
    dotted_folder.mkdir()
    (dotted_folder / 'data.txt').touch()

    output_folder = tmp_path / 'output'

    colab_transfer.copy_folder_structure(
        source=input_folder,
        destination=output_folder,
    )

    assert (output_folder / 'README').is_file()
    assert (output_folder / 'folder.with.dot' / 'data.txt').is_file()


def test_copy_file_raises_for_missing_source(input_folder, tmp_path):
    with pytest.raises(FileNotFoundError):
        colab_transfer.copy_file(
            file_name='missing.txt',
            source=input_folder,
            destination=tmp_path / 'output',
        )


def test_copy_folder_raises_for_missing_source(input_folder, tmp_path):
    with pytest.raises(FileNotFoundError):
        colab_transfer.copy_folder(
            folder_name='missing',
            source=input_folder,
            destination=tmp_path / 'output',
        )


def test_local_copy_does_not_check_or_mount_drive(input_folder, tmp_path, monkeypatch):
    is_mounted = Mock(return_value=False)
    mount = Mock()
    monkeypatch.setattr(transfer_module, 'is_google_drive_mounted', is_mounted)
    monkeypatch.setattr(transfer_module, 'mount_google_drive', mount)

    colab_transfer.copy_file(
        file_name='dummy_file.txt',
        source=input_folder,
        destination=tmp_path / 'output',
    )

    is_mounted.assert_not_called()
    mount.assert_not_called()


def test_folder_structure_mounts_drive_once(input_folder, tmp_path, monkeypatch):
    drive_root = tmp_path / 'drive'
    source = drive_root / 'input'
    shutil.copytree(input_folder, source)

    is_mounted = Mock(return_value=False)
    mount = Mock()
    monkeypatch.setattr(transfer_module, 'get_path_to_root_of_google_drive', lambda: str(drive_root))
    monkeypatch.setattr(transfer_module, 'is_google_drive_mounted', is_mounted)
    monkeypatch.setattr(transfer_module, 'mount_google_drive', mount)

    colab_transfer.copy_folder_structure(
        source=source,
        destination=tmp_path / 'output',
    )

    is_mounted.assert_called_once_with()
    mount.assert_called_once_with()
