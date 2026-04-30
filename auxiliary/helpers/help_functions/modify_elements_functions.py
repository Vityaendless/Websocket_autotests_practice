import random
import string


class ModifyElements:
    @staticmethod
    def get_random_elements(lst):
        rm = random.choice(lst)
        print(f"Random el: {rm}")
        return rm

    #можно попробовать обертку с выше????
    @staticmethod
    def get_random_different(arr, current_value):
        if len(arr) == 0:
            raise ValueError("List is empty")
        if all(x == current_value for x in arr):
            raise ValueError("All data the same")
        while True:
            candidate = random.choice(arr)
            if candidate != current_value:
                print(f"Random el: {candidate}")
                return candidate

    @staticmethod
    def get_str_without_first(s):
        return s[1:] if len(s) > 0 else s

    @staticmethod
    def get_str_without_last(s):
        return s[:-1] if len(s) > 0 else s

    @staticmethod
    def modify_random_char(s):
        if s:
            idx = random.randint(0, len(s)-1)
            new_char = random.choice(string.ascii_lowercase)
            modified = s[:idx] + new_char + s[idx+1:]
        else:
            modified = s
        return modified

    @staticmethod
    def create_channel(channel_type, market):
        return channel_type + "_" + market
