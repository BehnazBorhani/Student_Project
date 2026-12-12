
from .grades import avg


def student_status(grades):

    if avg(grades) > 10:
        return "ACC"

    else:
        return "REJ"
