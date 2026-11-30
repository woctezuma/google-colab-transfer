from contextlib import suppress
from pathlib import Path

from colab_transfer.utils import get_path_to_root_of_google_drive

with suppress(ModuleNotFoundError):
    from google.colab import drive


def mount_google_drive():
    """Mount Google Drive, printing a message if a Colab session is required."""
    try:
        drive.mount(get_path_to_root_of_google_drive())
    except NameError:
        print(
            'Google Drive cannot be mounted. Please ensure that a session of Colaboratory is running.',
        )
    except Exception as error:
        print(f'Google Drive could not be mounted: {error}')

    return


def is_google_drive_mounted():
    """Return True if the Google Drive mount point exists on the local filesystem."""
    google_drive_is_mounted = Path(get_path_to_root_of_google_drive()).exists()

    return google_drive_is_mounted


def main():
    mount_google_drive()

    print(f'Is Google Drive mounted? {is_google_drive_mounted()}')

    return True


if __name__ == '__main__':
    main()
