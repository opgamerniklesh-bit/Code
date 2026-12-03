def cube_size (size):
    volume = size ** 3
    return volume

def cude_num (size):
    if size % 3 == 0:
        return cube_size(size)
    else:
        return False
    
print(cude_num (21))