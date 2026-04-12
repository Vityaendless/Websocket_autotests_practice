class BasicAssertions:
    @staticmethod
    def check_equal(arg1, arg2):
        assert arg1 == arg2, f"{arg1} != {arg2}"
