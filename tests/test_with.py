class Show:
    def __enter__(self):
        return "进入时返回的东西"

    def __exit__(self, et, ev, tb):
        print("─" * 30)
        print("exc_type   =", et)              # <class 'ValueError'>
        print("exc_value  =", ev)              # invalid literal for int()...
        print("tb         =", tb)              # <traceback object at 0x...>
        print("tb 的类型  =", type(tb))
        return True     # 吞掉异常

with Show() as x:
    print("as 拿到:", x)
    int("abc")