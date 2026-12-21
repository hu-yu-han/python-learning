def print_file_info(name):
    f = None
    try:
        f = open(name,'r')
        f.readlines()

    except Exception as e:
        print("请输入正确路径")

    finally:
        if f:
            f.close()


def append_to_file(name , data):
    f = open(name,'a')
    f.write(data)
    f.close()