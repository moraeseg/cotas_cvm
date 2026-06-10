#Biblioteca de funções Gerais
import string


class BibGeral:

    @classmethod
    def text2value(cls, texto, dotdecimal="."):
        numbers = string.digits
        number = ""
        for char in texto:
            if (char in numbers) or (char == dotdecimal):
                if (char in numbers):
                    number = number + char
                else:
                    number = number + "."
        if number:
            try:
                number = float(number)
            except (TypeError, ValueError) as err :
                number = 0
        else:
            number = 0

        return number
