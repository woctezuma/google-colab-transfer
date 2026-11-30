import shutil
from pathlib import Path

from colab_transfer.google_drive import is_google_drive_mounted, mount_google_drive
from colab_transfer.utils import (
    get_path_to_home_of_google_drive,
    get_path_to_home_of_local_machine,
)


def copy_file(file_name, source=None, destination=None, verbose=True):
    """Copy a file from source to destination, unless it already exists there."""
    if not is_google_drive_mounted():
        mount_google_drive()

    if source is None:
        source = get_path_to_home_of_google_drive()

    if destination is None:
        destination = get_path_to_home_of_local_machine()
    else:
        Path(destination).mkdir(parents=True, exist_ok=True)

    input_file = Path(source) / file_name
    output_file = Path(destination) / file_name

    if output_file.exists():
        if verbose:
            print(f'File {output_file} already exists. Copy skipped.')
    else:
        if verbose:
            print(f'Copying {input_file} to {output_file}')

        try:
            shutil.copyfile(input_file, output_file)
        except FileNotFoundError:
            print(f'File {input_file} could not be found. Copy aborted.')

    return


def copy_folder(folder_name, source=None, destination=None, verbose=True):
    """Copy a folder from source to destination, unless it already exists there."""
    if not is_google_drive_mounted():
        mount_google_drive()

    if source is None:
        source = get_path_to_home_of_google_drive()

    if destination is None:
        destination = get_path_to_home_of_local_machine()
    else:
        Path(destination).mkdir(parents=True, exist_ok=True)

    input_folder = Path(source) / folder_name
    output_folder = Path(destination) / folder_name

    if output_folder.exists():
        if verbose:
            print(f'Folder {output_folder} already exists. Copy skipped.')
    else:
        if verbose:
            print(f'Copying {input_folder} to {output_folder}')

        try:
            shutil.copytree(src=input_folder, dst=output_folder)
        except FileNotFoundError:
            print(
                f'Folder {input_folder} could not be found. Copy aborted.',
            )

    return


def copy_folder_structure(source=None, destination=None, verbose=True):
    """Copy every file and folder at the root of source into destination."""
    if not is_google_drive_mounted():
        mount_google_drive()

    if source is None:
        source = get_path_to_home_of_google_drive()

    if destination is None:
        destination = get_path_to_home_of_local_machine()
    else:
        Path(destination).mkdir(parents=True, exist_ok=True)

    source_path = Path(source)

    files_and_folders = [str(path) for path in source_path.glob('*')]

    root_files = [str(path) for path in source_path.glob('*.*')]
    root_folders = set(files_and_folders).difference(root_files)

    if verbose:
        print(f'Files: {root_files}')
        print(f'Folders: {root_folders}')

    for f_name in root_files:
        file_name = Path(f_name).name

        copy_file(file_name, source=source, destination=destination, verbose=verbose)

    for f_name in root_folders:
        folder_name = Path(f_name).name + '/'

        copy_folder(
            folder_name,
            source=source,
            destination=destination,
            verbose=verbose,
        )

    return


def main():
    return True


if __name__ == '__main__':
    main()
