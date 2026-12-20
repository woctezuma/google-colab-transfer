import shutil
from pathlib import Path

from colab_transfer.google_drive import is_google_drive_mounted, mount_google_drive
from colab_transfer.utils import (
    get_path_to_home_of_google_drive,
    get_path_to_home_of_local_machine,
    get_path_to_root_of_google_drive,
)


def _is_google_drive_path(path):
    drive_root = Path(get_path_to_root_of_google_drive()).resolve()

    return Path(path).resolve().is_relative_to(drive_root)


def _mount_google_drive_if_needed(*paths):
    if any(_is_google_drive_path(path) for path in paths) and not is_google_drive_mounted():
        mount_google_drive()


def _prepare_copy(source, destination):
    if source is None:
        source = get_path_to_home_of_google_drive()

    if destination is None:
        destination = get_path_to_home_of_local_machine()

    _mount_google_drive_if_needed(source, destination)
    Path(destination).mkdir(parents=True, exist_ok=True)

    return source, destination


def _copy_file(file_name, source, destination, verbose):
    input_file = Path(source) / file_name
    output_file = Path(destination) / file_name

    if output_file.exists():
        if verbose:
            print(f'File {output_file} already exists. Copy skipped.')

        return

    if verbose:
        print(f'Copying {input_file} to {output_file}')

    shutil.copyfile(input_file, output_file)


def _copy_folder(folder_name, source, destination, verbose):
    input_folder = Path(source) / folder_name
    output_folder = Path(destination) / folder_name

    if output_folder.exists():
        if verbose:
            print(f'Folder {output_folder} already exists. Copy skipped.')

        return

    if verbose:
        print(f'Copying {input_folder} to {output_folder}')

    shutil.copytree(src=input_folder, dst=output_folder)


def copy_file(file_name, source=None, destination=None, verbose=True):
    """Copy a file from source to destination, unless it already exists there."""
    source, destination = _prepare_copy(source, destination)

    _copy_file(file_name, source, destination, verbose)


def copy_folder(folder_name, source=None, destination=None, verbose=True):
    """Copy a folder from source to destination, unless it already exists there."""
    source, destination = _prepare_copy(source, destination)

    _copy_folder(folder_name, source, destination, verbose)


def copy_folder_structure(source=None, destination=None, verbose=True):
    """Copy every file and folder at the root of source into destination."""
    source, destination = _prepare_copy(source, destination)
    source_path = Path(source)

    files_and_folders = sorted(source_path.iterdir())
    root_files = [path for path in files_and_folders if path.is_file()]
    root_folders = [path for path in files_and_folders if path.is_dir()]

    if verbose:
        print(f'Files: {root_files}')
        print(f'Folders: {root_folders}')

    for file_path in root_files:
        _copy_file(file_path.name, source, destination, verbose)

    for folder_path in root_folders:
        _copy_folder(folder_path.name, source, destination, verbose)


def main():
    return True


if __name__ == '__main__':
    main()
