def grade_function():
    mark:int = int(input("enter mark"))
    assert 0<= mark <=100 
    if mark >= 85: 
        return "HD"
    elif mark >= 70:
        return "D"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "P"
    else:
        return "F"
except AssertionError:
    return "invalid number"