def get_path_to_root():
    """Return the path to the root of the Colab local filesystem."""
    path_to_root = '/content/'

    return path_to_root


def get_path_to_root_of_google_drive():
    """Return the path to the root of the mounted Google Drive."""
    path_to_root_of_google_drive = get_path_to_root() + 'drive/'

    return path_to_root_of_google_drive


def get_path_to_home_of_local_machine():
    """Return the path to the home folder of the Colab local machine."""
    path_to_home_of_local_machine = get_path_to_root()

    return path_to_home_of_local_machine


def get_path_to_home_of_google_drive():
    """Return the path to the home folder ('My Drive') on Google Drive."""
    path_to_home_of_google_drive = get_path_to_root_of_google_drive() + 'My Drive/'

    return path_to_home_of_google_drive


def main():
    """Print the well-known Colab paths."""
    for folder in [
        get_path_to_root(),
        get_path_to_root_of_google_drive(),
        get_path_to_home_of_local_machine(),
        get_path_to_home_of_google_drive(),
    ]:
        print(f'Folder: {folder}')

    return True


if __name__ == '__main__':
    main()
