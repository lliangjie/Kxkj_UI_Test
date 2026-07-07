import os


def get_base_path(*arg):
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fina_path = os.path.join(base_path,*arg)
    return fina_path


if __name__ == '__main__':
    get_base_path('name','name1','name2')