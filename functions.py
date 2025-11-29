FILEPATH = 'todos.txt'


def get_tasks(filepath=FILEPATH):
    """
    Read a text file and return to the list of
    to do items.
    :param filepath: files/todos.txt
    :return: list of to do items
    """
    with open(filepath, 'r') as read_file:
        tasks_from_file = read_file.readlines()
    return tasks_from_file


def save_tasks(tasks_to_save, filepath=FILEPATH):
    """
    Write a list of to do items to the file.
    :param tasks_to_save: list of to do items
    :param filepath: files/todos.txt
    :return: none
    """
    with open(filepath, 'w') as write_file:
        write_file.writelines(tasks_to_save)


if __name__ == "__main__":
    print("Hello")
    print(__name__)