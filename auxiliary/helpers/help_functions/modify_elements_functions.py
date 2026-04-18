import random
import string


class ModifyElements:
    @staticmethod
    def get_random_elements(lst):
        return random.choice(lst)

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
