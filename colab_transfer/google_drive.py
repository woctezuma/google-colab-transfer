from pathlib import Path

from colab_transfer.utils import get_path_to_root_of_google_drive

try:
    from google.colab import drive
except ModuleNotFoundError:
    drive = None


def mount_google_drive():
    """Mount Google Drive, raising an error if the mount fails."""
    if drive is None:
        raise RuntimeError(
            'Google Drive cannot be mounted. Please ensure that a session of Colaboratory is running.',
        )

    try:
        drive.mount(get_path_to_root_of_google_drive())
    except Exception as error:
        raise RuntimeError(f'Google Drive could not be mounted: {error}') from error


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
