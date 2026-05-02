class BasicAssertions:
    @staticmethod
    def check_equal(arg1, arg2):
        print(f'Check params: {arg1} WITH {arg2}')
        assert arg1 == arg2, f"{arg1} != {arg2}"

    @staticmethod
    def check_not_equal(arg1, arg2):
        assert arg1 != arg2, f"{arg1} == {arg2}"

    @staticmethod
    def check_more_than(arg1, arg2):
        print(f'Check params: {arg1} > {arg2}')
        assert arg1 > arg2, f'Arg1: {arg1} less than Arg2: {arg2}'

    @staticmethod
    def check_more_or_equal(arg1, arg2):
        print(f'Check params: {arg1} >= {arg2}')
        assert arg1 >= arg2, f'Arg1: {arg1} less than Arg2: {arg2}'

    @staticmethod
    def check_sub_in_full(full, sub):
        print(f'Check that: {sub} IN {full}')
        assert sub in full, f"'{sub}' not in '{full}'"

    @staticmethod
    def fail_method(message):
        assert False, message
