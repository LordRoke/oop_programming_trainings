class BaseClass:
    pass

    @classmethod
    def print_message(cls, input_message) -> None:
        print(input_message)


BaseClass.print_message("test message")