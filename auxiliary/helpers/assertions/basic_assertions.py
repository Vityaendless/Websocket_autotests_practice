class BasicAssertions:
    @staticmethod
    def check_equal(arg1, arg2):
        assert arg1 == arg2, f"{arg1} != {arg2}"

    @staticmethod
    def check_not_equal(arg1, arg2):
        assert arg1 != arg2, f"{arg1} == {arg2}"

    @staticmethod
    def check_sub_in_full(full, sub):
        assert sub in full, f"'{sub}' not in '{full}'"

    @staticmethod
    def fail_method(message):
        assert False, message
