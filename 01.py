''''''

'''
一、Python基础与特性
1. Python是解释型语言还是编译型语言？请简述其执行过程。
Python是一种解释型语言，但它的执行过程实际上结合了编译和解释：
• 源代码首先被编译为字节码（.pyc文件）
• 字节码在Python虚拟机（PVM）中逐行解释执行
• Python是动态类型语言，类型检查在运行时进行

2. 列举Python的4个核心特点，并简要说明。
1) 简洁易读：语法清晰，强制缩进，代码可读性高
2) 动态类型：变量无需声明类型，类型在运行时确定
3) 面向对象：完全支持面向对象编程（封装、继承、多态）
4) 丰富的库：标准库强大，第三方库生态丰富

3. 请解释Python中的is和==运算符的区别，并举例说明。
• ==：比较两个对象的值是否相等
• is：比较两个对象是否是同一个对象（内存地址相同）
• 示例：小整数（-5到256）在Python中会被缓存，所以a is b可能为True，但大整数则不同

4. Python中的可变对象和不可变对象有哪些？为什么说理解这一点对编写正确的Python代码至关重要？
• 不可变对象：int, float, str, tuple, frozenset, bytes
• 可变对象：list, dict, set, bytearray, 自定义类实例

理解这一点很重要，因为：
• 函数参数传递时，对不可变对象的修改不会影响原对象
• 可变对象作为默认参数时会产生意外的副作用
• 线程安全：不可变对象天然线程安全

5. 请解释Python的GIL（全局解释器锁）是什么？它对多线程程序有什么影响？
GIL是CPython解释器中的一把锁，确保同一时刻只有一个线程执行Python字节码。影响：
• CPU密集型多线程程序无法充分利用多核
• I/O密集型任务影响较小（线程在I/O等待时会释放GIL）
• 解决方式：使用多进程、协程或换用其他解释器（如PyPy）

二、数据结构与操作
6. 列表（list）和元组（tuple）的主要区别是什么？分别在什么场景下使用它们？
• 列表：可变，用[]定义，支持增删改
• 元组：不可变，用()定义，创建后不能修改

使用场景：
• 列表：数据集合需要修改的场景
• 元组：作为字典键、函数返回值、保护数据不被修改

7. 字典（dict）的键（key）有什么限制？为什么列表不能作为字典的键？
字典键必须是可哈希的（实现了__hash__()和__eq__()方法）。列表是可变对象，哈希值会随着内容改变而改变，不符合字典键的不可变性要求。

8. 什么是列表推导式？请写一个将[1, 2, 3, 4]中每个元素平方的列表推导式。

9. 使用*args和**kwargs的目的是什么？请写一个函数示例说明其用法。

10. 写一个函数，接收一个列表，返回一个去重后且保持原顺序的新列表（即实现有序去重）。

三、函数与面向对象
11. 请解释Python中@staticmethod和@classmethod装饰器的区别与用途，并各举一个典型使用场景。
• @staticmethod：静态方法，不接收隐式参数，当作普通函数但放在类中便于组织
• @classmethod：类方法，第一个参数是cls，可以访问和修改类属性

12. 什么是Python的装饰器？它的实现原理是什么？请写一个记录函数运行时间的简单装饰器。

13. 请简述Python的__new__和__init__方法分别在对象创建过程中扮演什么角色。
• __new__：静态方法，负责创建并返回对象实例（分配内存）
• __init__：实例方法，负责初始化实例属性（初始化内存）
• 流程：__new__创建实例 → __init__初始化实例 → 返回实例

14. Python中的"鸭子类型"是什么意思？它对Python的动态特性有何贡献？
鸭子类型："如果它走起来像鸭子，叫起来像鸭子，那么它就是鸭子"。
Python不关心对象的类型，只关心对象是否有需要的方法或属性。这使得Python代码更加灵活，支持多态而不需要继承。

15. 什么是描述符？property装饰器是如何利用描述符实现的？
描述符是实现了__get__、__set__或__delete__方法的类。property装饰器内部使用描述符实现属性的获取、设置和删除操作。

四、高级概念与内存管理
16. 请解释Python的生成器和迭代器。使用yield关键字有什么好处？

17. 什么是上下文管理器？除了with open(...) as f:这种用法，如何自定义一个上下文管理器？

18. Python的垃圾回收机制主要基于什么？请解释引用计数和循环引用，以及gc模块如何解决循环引用问题。
Python垃圾回收主要基于引用计数，辅以标记-清除和分代回收：
• 引用计数：每个对象维护引用计数，为0时立即回收
• 循环引用：对象相互引用，引用计数永不为0，导致内存泄漏
• 标记-清除：定期扫描，标记可达对象，清除不可达对象
• 分代回收：根据对象存活时间分为三代，越老的对象检查频率越低

19. 深拷贝和浅拷贝的区别是什么？copy模块的copy和deepcopy函数有何不同？

20. 解释一下Python中的协程概念。asyncio库中的async和await关键字是如何工作的？

协程是一种更轻量级的线程，可以在单个线程内实现并发。async定义异步函数，await暂停当前协程，等待异步操作完成，同时让出控制权给事件循环。

'''

# 8. 什么是列表推导式？请写一个将[1, 2, 3, 4]中每个元素平方的列表推导式。
# 列表推导式：将[1, 2, 3, 4]中每个元素平方
numbers = [1, 2, 3, 4]
squared_numbers = [x ** 2 for x in numbers]

print(f"原始列表: {numbers}")
print(f"平方后的列表: {squared_numbers}")

# 扩展：带条件的列表推导式
even_squares = [x ** 2 for x in numbers if x % 2 == 0]
print(f"偶数的平方: {even_squares}")

# 嵌套循环的列表推导式
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [item for row in matrix for item in row]
print(f"二维列表扁平化: {flattened}")


# 9. 使用*args和**kwargs的目的是什么？请写一个函数示例说明其用法。
def example_function(required_arg, *args, **kwargs):
    """
    演示*args和**kwargs用法的函数
    参数:
        required_arg: 必需参数
        *args: 可变数量的位置参数，以元组形式接收
        **kwargs: 可变数量的关键字参数，以字典形式接收
    """
    print(f"必需参数: {required_arg}")

    if args:
        print(f"位置参数(*args): {args}")
        print(f"args类型: {type(args)}")

    if kwargs:
        print(f"关键字参数(**kwargs): {kwargs}")
        print(f"kwargs类型: {type(kwargs)}")


# 测试函数调用
print("测试1: 只传递必需参数")
example_function("必需值")

print("\n测试2: 传递必需参数和位置参数")
example_function("必需值", 1, 2, 3, 4)

print("\n测试3: 传递必需参数和关键字参数")
example_function("必需值", name="Alice", age=30, city="Beijing")

print("\n测试4: 传递所有类型的参数")
example_function("必需值", 1, 2, 3, name="Bob", score=95)


# 实用示例：包装函数
def logger(func):
    """记录函数调用信息的装饰器"""

    def wrapper(*args, **kwargs):
        print(f"调用函数: {func.__name__}")
        print(f"参数: args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"返回值: {result}")
        return result

    return wrapper


@logger
def add(a, b):
    return a + b


@logger
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print("\n装饰器测试:")
add(5, 3)
greet("Alice", greeting="Hi")


# 10. 写一个函数，接收一个列表，返回一个去重后且保持原顺序的新列表（即实现有序去重）
def ordered_unique(iterable):
    """
    返回去重后保持原顺序的新列表
    参数:
        iterable: 可迭代对象
    返回:
        去重后保持原顺序的列表
    """
    seen = set()
    result = []

    for item in iterable:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result


def ordered_unique_comprehension(iterable):
    """使用列表推导式和有序字典的实现"""
    from collections import OrderedDict
    return list(OrderedDict.fromkeys(iterable))


def ordered_unique_python38(iterable):
    """Python 3.7+ 字典保持插入顺序的实现"""
    return list(dict.fromkeys(iterable))


# 测试用例
test_cases = [
    [1, 2, 3, 2, 1, 4, 5, 4],  # 普通列表
    ['a', 'b', 'a', 'c', 'b', 'd'],  # 字符串列表
    [3, 2, 1, 2, 3],  # 数字列表
    [],  # 空列表
    [1, 1, 1, 1],  # 全相同
    ['apple', 'banana', 'apple', 'orange', 'banana'],  # 水果列表
    [None, 1, None, 2, 1],  # 包含None
]

print("测试 ordered_unique 函数:")
for i, test_case in enumerate(test_cases, 1):
    original = test_case.copy()
    result = ordered_unique(test_case)
    print(f"测试 {i}: {original} -> {result}")
    # 验证原列表未被修改
    assert original == test_case, f"原列表被修改: {test_case}"

print("\n测试其他实现方式:")
test_list = [1, 2, 3, 2, 1, 4]
print(f"原列表: {test_list}")
print(f"方法1 (set): {ordered_unique(test_list)}")
print(f"方法2 (OrderedDict): {ordered_unique_comprehension(test_list)}")
print(f"方法3 (dict Python3.7+): {ordered_unique_python38(test_list)}")

# 性能比较
import time


def benchmark():
    """性能测试"""
    large_list = list(range(10000)) * 2  # 20000个元素，有重复

    # 测试方法1
    start = time.time()
    ordered_unique(large_list)
    time1 = time.time() - start

    # 测试方法2
    start = time.time()
    ordered_unique_comprehension(large_list)
    time2 = time.time() - start

    # 测试方法3
    start = time.time()
    ordered_unique_python38(large_list)
    time3 = time.time() - start

    print(f"\n性能测试 (列表长度: {len(large_list)}):")
    print(f"方法1 (set): {time1:.6f}秒")
    print(f"方法2 (OrderedDict): {time2:.6f}秒")
    print(f"方法3 (dict): {time3:.6f}秒")


# 12. 什么是Python的装饰器？它的实现原理是什么？请写一个记录函数运行时间的简单装饰器。
import functools


def timer(func):
    """
     记录函数运行时间的装饰器
     功能:
     1. 记录函数开始和结束时间
     2. 计算并打印函数执行时间
     3. 支持多次调用统计
     """

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        execution_time = end - start
        return result

    return wrapper


# 16. 请解释Python的生成器和迭代器。使用yield关键字有什么好处？
# 迭代器示例
class CounterIterator:
    """自定义迭代器类"""

    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value


# 生成器函数
def count_generator(start, end):
    """生成器函数，使用yield"""
    current = start
    while current < end:
        yield current
        current += 1


# 生成器表达式
def generator_expression_demo():
    """生成器表达式示例"""
    # 列表推导式：立即计算所有值
    squares_list = [x ** 2 for x in range(5)]
    print(f"列表推导式: {squares_list}")

    # 生成器表达式：惰性计算
    squares_gen = (x ** 2 for x in range(5))
    print(f"生成器表达式: {squares_gen}")
    print(f"生成器值: {list(squares_gen)}")


# 无限生成器
def infinite_counter():
    """无限计数器生成器"""
    count = 0
    while True:
        yield count
        count += 1


# 管道式生成器
def read_lines(filename):
    """读取文件行的生成器"""
    with open(filename, 'r', encoding='utf-8') as file:
        for line in file:
            yield line.strip()


def filter_comments(lines):
    """过滤注释行的生成器"""
    for line in lines:
        if not line.startswith('#'):
            yield line


def parse_numbers(lines):
    """解析数字的生成器"""
    for line in lines:
        for num_str in line.split():
            try:
                yield float(num_str)
            except ValueError:
                continue


# 测试函数
def test_iterators():
    print("1. 测试自定义迭代器:")
    counter = CounterIterator(0, 5)
    for num in counter:
        print(num, end=' ')
    print()

    print("\n2. 测试生成器函数:")
    gen = count_generator(0, 5)
    for num in gen:
        print(num, end=' ')
    print()

    print("\n3. 生成器表达式演示:")
    generator_expression_demo()

    print("\n4. 测试无限生成器:")
    infinite_gen = infinite_counter()
    for i in range(5):
        print(next(infinite_gen), end=' ')
    print()


def test_memory_efficiency():
    """测试生成器的内存效率"""
    import sys

    print("\n5. 内存使用对比:")

    # 列表方式：占用大量内存
    big_list = [x for x in range(1000000)]
    list_size = sys.getsizeof(big_list)
    print(f"列表占用内存: {list_size / 1024 / 1024:.2f} MB")

    # 生成器方式：几乎不占内存
    big_gen = (x for x in range(1000000))
    gen_size = sys.getsizeof(big_gen)
    print(f"生成器占用内存: {gen_size / 1024:.2f} KB")

    del big_list  # 释放内存


def test_pipeline():
    """测试生成器管道"""
    print("\n6. 测试生成器管道:")

    # 创建测试文件
    test_content = """# 这是一个测试文件
1 2 3
# 注释行
4.5 6.7
8 9 10
# 另一个注释
11.2"""

    with open('test_data.txt', 'w', encoding='utf-8') as f:
        f.write(test_content)

    # 构建处理管道
    lines = read_lines('test_data.txt')
    filtered = filter_comments(lines)
    numbers = parse_numbers(filtered)

    print("从文件中提取的数字:")
    for num in numbers:
        print(num, end=' ')
    print()

    import os
    os.remove('test_data.txt')


def fibonacci_generator():
    """斐波那契数列生成器"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def coroutine_example():
    """协程示例"""

    def grep(pattern):
        """搜索包含pattern的行"""
        print(f"搜索模式: {pattern}")
        while True:
            line = yield
            if pattern in line:
                print(f"找到: {line}")

    # 使用协程
    g = grep("python")
    next(g)  # 启动协程
    g.send("I love python")
    g.send("python is great")
    g.send("java is also good")
    g.close()


def send_value_to_generator():
    """向生成器发送值"""

    def running_average():
        """计算运行平均值"""
        total = 0
        count = 0
        average = 0

        while True:
            value = yield average
            if value is None:
                break
            total += value
            count += 1
            average = total / count

    avg_gen = running_average()
    next(avg_gen)  # 启动生成器

    values = [10, 20, 30, 40, 50]
    for val in values:
        current_avg = avg_gen.send(val)
        print(f"添加值 {val}, 当前平均值: {current_avg}")

    avg_gen.close()


if __name__ == "__main__":
    print("生成器和迭代器演示")
    print("=" * 50)

    test_iterators()
    test_memory_efficiency()
    test_pipeline()

    print("\n7. 斐波那契数列生成器:")
    fib = fibonacci_generator()
    for i in range(10):
        print(next(fib), end=' ')
    print()

    print("\n8. 协程示例:")
    coroutine_example()

    print("\n9. 向生成器发送值:")
    send_value_to_generator()

    print("\n总结:")
    print("1. 迭代器：实现了__iter__和__next__方法的对象")
    print("2. 生成器：使用yield的函数，返回生成器对象")
    print("3. yield优势：")
    print("   - 惰性计算，节省内存")
    print("   - 状态保持，可暂停和恢复")
    print("   - 支持协程，可双向通信")
    print("   - 代码简洁，易于阅读")

# 17.什么是上下文管理器？除了with open(...) as f:这种用法，如何自定义一个上下文管理器？
import time
import sqlite3
from contextlib import contextmanager


# 方法1：使用类实现上下文管理器
class TimerContext:
    """计时上下文管理器"""

    def __init__(self, name="操作"):
        self.name = name
        self.start_time = None
        self.elapsed_time = None

    def __enter__(self):
        """进入上下文时调用"""
        self.start_time = time.time()
        print(f"[{self.name}] 开始执行...")
        return self  # 可以返回一个对象供as使用

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出上下文时调用"""
        self.elapsed_time = time.time() - self.start_time
        print(f"[{self.name}] 执行完成，耗时: {self.elapsed_time:.6f}秒")

        # 如果发生异常，exc_type不为None
        if exc_type is not None:
            print(f"[{self.name}] 发生异常: {exc_type.__name__}: {exc_val}")

        # 返回True表示异常已被处理，False表示异常继续传播
        return False


class DatabaseConnection:
    """数据库连接上下文管理器"""

    def __init__(self, db_path):
        self.db_path = db_path
        self.connection = None

    def __enter__(self):
        self.connection = sqlite3.connect(self.db_path)
        print(f"连接到数据库: {self.db_path}")
        return self.connection

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connection:
            if exc_type is None:
                self.connection.commit()
                print("事务已提交")
            else:
                self.connection.rollback()
                print("事务已回滚")

            self.connection.close()
            print("数据库连接已关闭")

        # 返回True表示异常已被处理
        return False


class FileLock:
    """文件锁上下文管理器"""

    def __init__(self, filename):
        self.filename = filename
        self.lockfile = filename + '.lock'

    def __enter__(self):
        import os

        # 尝试创建锁文件
        try:
            self.fd = os.open(self.lockfile, os.O_CREAT | os.O_EXCL | os.O_RDWR)
            print(f"获取文件锁: {self.lockfile}")
            return self
        except FileExistsError:
            print(f"文件已被锁定: {self.filename}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        import os

        # 释放锁
        os.close(self.fd)
        os.remove(self.lockfile)
        print(f"释放文件锁: {self.lockfile}")


# 方法2：使用contextlib.contextmanager装饰器
from contextlib import contextmanager


@contextmanager
def temporary_file(content):
    """创建临时文件的上下文管理器"""
    import tempfile
    import os

    try:
        # 进入上下文时的操作（相当于__enter__）
        temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt')
        temp_file.write(content)
        temp_file.flush()
        print(f"创建临时文件: {temp_file.name}")

        yield temp_file.name  # 将文件名提供给as语句

    finally:
        # 退出上下文时的操作（相当于__exit__）
        if os.path.exists(temp_file.name):
            os.unlink(temp_file.name)
            print(f"删除临时文件: {temp_file.name}")


@contextmanager
def change_directory(path):
    """切换工作目录的上下文管理器"""
    import os

    original_dir = os.getcwd()

    try:
        os.chdir(path)
        print(f"切换到目录: {path}")
        yield
    finally:
        os.chdir(original_dir)
        print(f"切换回目录: {original_dir}")


# 方法3：使用contextlib的其他工具
from contextlib import closing, suppress, redirect_stdout, redirect_stderr
import io


# 嵌套上下文管理器示例
def nested_contexts():
    """嵌套使用多个上下文管理器"""
    print("\n嵌套上下文管理器示例:")

    with TimerContext("嵌套操作"):
        with change_directory("/tmp"):
            print(f"当前目录: {os.getcwd()}")
            time.sleep(0.1)


# 异步上下文管理器（Python 3.5+）
class AsyncResource:
    """异步上下文管理器示例"""

    async def __aenter__(self):
        print("异步上下文管理器：进入")
        await asyncio.sleep(0.1)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print("异步上下文管理器：退出")
        await asyncio.sleep(0.1)


# 测试函数
def test_timer_context():
    print("1. 测试计时上下文管理器:")

    with TimerContext("测试操作") as timer:
        time.sleep(0.5)
        result = sum(range(10000))

    print(f"操作结果: {result}")
    print(f"实际耗时: {timer.elapsed_time:.6f}秒")


def test_database_context():
    print("\n2. 测试数据库上下文管理器:")

    import tempfile
    import os

    # 创建临时数据库
    temp_db = tempfile.NamedTemporaryFile(suffix='.db', delete=False)
    temp_db.close()

    try:
        with DatabaseConnection(temp_db.name) as conn:
            cursor = conn.cursor()
            cursor.execute("CREATE TABLE test (id INTEGER, name TEXT)")
            cursor.execute("INSERT INTO test VALUES (1, 'Alice')")
            cursor.execute("INSERT INTO test VALUES (2, 'Bob')")
            cursor.execute("SELECT * FROM test")

            rows = cursor.fetchall()
            print("查询结果:", rows)

    finally:
        # 清理临时文件
        if os.path.exists(temp_db.name):
            os.unlink(temp_db.name)


def test_contextmanager_decorator():
    print("\n3. 测试contextmanager装饰器:")

    with temporary_file("Hello, World!") as filename:
        print(f"临时文件内容:")
        with open(filename, 'r') as f:
            print(f.read())

    print("\n测试目录切换:")
    with change_directory("/"):
        print(f"当前目录: {os.getcwd()}")
        print(f"目录内容示例: {os.listdir('.')[:5]}")


def test_contextlib_utilities():
    print("\n4. 测试contextlib工具:")

    # closing: 自动关闭对象
    print("使用closing:")
    with closing(open('test.txt', 'w')) as f:
        f.write("测试内容")

    # suppress: 抑制指定异常
    print("\n使用suppress抑制异常:")
    with suppress(FileNotFoundError):
        os.remove("nonexistent_file.txt")
        print("这行不会执行")
    print("程序继续执行，未因异常中断")

    # redirect_stdout: 重定向标准输出
    print("\n使用redirect_stdout:")
    f = io.StringIO()
    with redirect_stdout(f):
        print("这行输出被重定向")
        print("不会在控制台显示")

    print(f"捕获的输出: {f.getvalue()}")


def test_error_handling():
    print("\n5. 测试上下文管理器中的异常处理:")

    class ErrorContext:
        def __enter__(self):
            print("进入上下文")
            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            print(f"退出上下文，异常类型: {exc_type}")
            if exc_type is not None:
                print(f"异常值: {exc_val}")
                # 返回True表示异常已处理
                return True
            return False

    print("测试异常被处理的情况:")
    with ErrorContext():
        print("执行正常操作")
        raise ValueError("测试异常")

    print("\n测试异常未被处理的情况:")
    try:
        with ErrorContext() as ec:
            print("执行操作")
            # 这里不处理异常，让异常传播
            raise RuntimeError("致命错误")
    except RuntimeError as e:
        print(f"捕获到异常: {e}")


def test_performance():
    print("\n6. 性能测试：对比有/无上下文管理器:")

    # 传统方式
    start = time.time()
    file = None
    try:
        file = open('performance_test.txt', 'w')
        file.write("性能测试" * 1000)
    finally:
        if file:
            file.close()
    traditional_time = time.time() - start

    # 上下文管理器方式
    start = time.time()
    with open('performance_test.txt', 'w') as file:
        file.write("性能测试" * 1000)
    context_time = time.time() - start

    print(f"传统方式: {traditional_time:.6f}秒")
    print(f"上下文管理器方式: {context_time:.6f}秒")

    # 清理
    import os
    os.remove('performance_test.txt')


if __name__ == "__main__":
    import os

    print("上下文管理器演示")
    print("=" * 50)

    test_timer_context()
    test_database_context()
    test_contextmanager_decorator()
    test_contextlib_utilities()
    test_error_handling()
    test_performance()
    nested_contexts()

    print("\n总结:")
    print("1. 上下文管理器确保资源被正确获取和释放")
    print("2. 实现方式：类（__enter__/__exit__）或@contextmanager装饰器")
    print("3. 常见应用：文件操作、数据库连接、锁、计时等")
    print("4. 支持异常处理，确保资源清理")
    print("5. contextlib模块提供了许多有用的工具")

# 19. 深拷贝和浅拷贝的区别是什么？copy模块的copy和deepcopy函数有何不同？
import copy


def demonstrate_shallow_copy():
    """演示浅拷贝"""
    print("=" * 50)
    print("浅拷贝演示")
    print("=" * 50)

    # 原始对象
    original = [[1, 2, 3], [4, 5, 6], {'a': 1, 'b': 2}]
    print(f"原始对象: {original}")
    print(f"原始对象ID: {id(original)}")
    print(f"原始对象内部元素ID: {[id(x) for x in original]}")

    # 浅拷贝
    shallow_copied = copy.copy(original)
    print(f"\n浅拷贝对象: {shallow_copied}")
    print(f"浅拷贝对象ID: {id(shallow_copied)}")
    print(f"浅拷贝对象内部元素ID: {[id(x) for x in shallow_copied]}")

    # 修改原始对象的顶层元素
    original.append([7, 8, 9])
    print(f"\n修改后原始对象: {original}")
    print(f"修改后浅拷贝对象: {shallow_copied}")
    print("说明：浅拷贝不复制嵌套对象，所以添加新元素不影响浅拷贝")

    # 修改原始对象的嵌套元素
    original[0][0] = 100
    print(f"\n修改嵌套后原始对象: {original}")
    print(f"修改嵌套后浅拷贝对象: {shallow_copied}")
    print("说明：浅拷贝共享嵌套对象，所以修改嵌套元素会影响浅拷贝")


def demonstrate_deep_copy():
    """演示深拷贝"""
    print("\n" + "=" * 50)
    print("深拷贝演示")
    print("=" * 50)

    # 原始对象
    original = [[1, 2, 3], [4, 5, 6], {'a': 1, 'b': 2}]
    print(f"原始对象: {original}")
    print(f"原始对象ID: {id(original)}")
    print(f"原始对象内部元素ID: {[id(x) for x in original]}")

    # 深拷贝
    deep_copied = copy.deepcopy(original)
    print(f"\n深拷贝对象: {deep_copied}")
    print(f"深拷贝对象ID: {id(deep_copied)}")
    print(f"深拷贝对象内部元素ID: {[id(x) for x in deep_copied]}")

    # 修改原始对象的顶层元素
    original.append([7, 8, 9])
    print(f"\n修改后原始对象: {original}")
    print(f"修改后深拷贝对象: {deep_copied}")

    # 修改原始对象的嵌套元素
    original[0][0] = 100
    original[2]['a'] = 200
    print(f"\n修改嵌套后原始对象: {original}")
    print(f"修改嵌套后深拷贝对象: {deep_copied}")
    print("说明：深拷贝完全复制所有嵌套对象，所以修改不影响深拷贝")


def demonstrate_custom_class():
    """演示自定义类的拷贝"""
    print("\n" + "=" * 50)
    print("自定义类拷贝演示")
    print("=" * 50)

    class Person:
        def __init__(self, name, friends=None):
            self.name = name
            self.friends = friends if friends is not None else []

        def __repr__(self):
            return f"Person(name={self.name!r}, friends={self.friends})"

        def __deepcopy__(self, memo):
            """自定义深拷贝方法"""
            # 避免无限递归
            if id(self) in memo:
                return memo[id(self)]

            # 创建新对象
            cls = self.__class__
            result = cls.__new__(cls)
            memo[id(self)] = result

            # 深度复制属性
            result.name = copy.deepcopy(self.name, memo)
            result.friends = copy.deepcopy(self.friends, memo)

            return result

    # 创建循环引用
    alice = Person("Alice")
    bob = Person("Bob")
    alice.friends.append(bob)
    bob.friends.append(alice)

    print("原始对象 (循环引用):")
    print(f"Alice: {alice}")
    print(f"Bob: {bob}")

    # 浅拷贝
    alice_shallow = copy.copy(alice)
    print(f"\nAlice浅拷贝: {alice_shallow}")
    print(f"浅拷贝后Alice的friends ID: {id(alice.friends)}")
    print(f"浅拷贝对象的friends ID: {id(alice_shallow.friends)}")
    print("说明：浅拷贝共享friends列表")

    # 深拷贝
    alice_deep = copy.deepcopy(alice)
    print(f"\nAlice深拷贝: {alice_deep}")
    print("说明：深拷贝正确处理循环引用")


def demonstrate_copy_methods():
    """演示不同的拷贝方法"""
    print("\n" + "=" * 50)
    print("不同拷贝方法对比")
    print("=" * 50)

    original = [[1, 2], [3, 4]]

    # 1. 赋值（不是拷贝）
    assigned = original
    print("1. 赋值操作:")
    print(f"   original ID: {id(original)}, assigned ID: {id(assigned)}")
    print(f"   修改assigned[0][0] = 100")
    assigned[0][0] = 100
    print(f"   original: {original}, assigned: {assigned}")

    # 重置
    original = [[1, 2], [3, 4]]

    # 2. 切片拷贝（浅拷贝）
    sliced = original[:]
    print("\n2. 切片拷贝（浅拷贝）:")
    print(f"   original ID: {id(original)}, sliced ID: {id(sliced)}")
    print(f"   original[0] ID: {id(original[0])}, sliced[0] ID: {id(sliced[0])}")

    # 3. list()构造函数（浅拷贝）
    list_copy = list(original)
    print("\n3. list()构造函数（浅拷贝）:")
    print(f"   original ID: {id(original)}, list_copy ID: {id(list_copy)}")

    # 4. 字典的copy方法（浅拷贝）
    dict_original = {'a': [1, 2], 'b': [3, 4]}
    dict_copy = dict_original.copy()
    print("\n4. 字典的copy方法（浅拷贝）:")
    print(f"   dict_original ID: {id(dict_original)}, dict_copy ID: {id(dict_copy)}")
    print(f"   dict_original['a'] ID: {id(dict_original['a'])}, dict_copy['a'] ID: {id(dict_copy['a'])}")


def demonstrate_performance():
    """演示性能差异"""
    print("\n" + "=" * 50)
    print("性能测试")
    print("=" * 50)

    import time

    # 创建大数据结构
    big_data = [[i for i in range(1000)] for _ in range(1000)]

    # 测试浅拷贝性能
    start = time.time()
    shallow_result = copy.copy(big_data)
    shallow_time = time.time() - start

    # 测试深拷贝性能
    start = time.time()
    deep_result = copy.deepcopy(big_data)
    deep_time = time.time() - start

    print(f"数据结构大小: 1000x1000 列表")
    print(f"浅拷贝时间: {shallow_time:.4f}秒")
    print(f"深拷贝时间: {deep_time:.4f}秒")
    print(f"深拷贝/浅拷贝时间比: {deep_time / shallow_time:.2f}倍")


def test_copy_with_immutables():
    """测试不可变对象的拷贝"""
    print("\n" + "=" * 50)
    print("不可变对象拷贝测试")
    print("=" * 50)

    # 元组（不可变）包含可变元素
    original_tuple = ([1, 2], [3, 4])
    print(f"原始元组: {original_tuple}")

    # 浅拷贝
    shallow_tuple = copy.copy(original_tuple)
    print(f"\n浅拷贝元组: {shallow_tuple}")
    print(f"original_tuple[0] ID: {id(original_tuple[0])}")
    print(f"shallow_tuple[0] ID: {id(shallow_tuple[0])}")

    # 深拷贝
    deep_tuple = copy.deepcopy(original_tuple)
    print(f"\n深拷贝元组: {deep_tuple}")
    print(f"original_tuple[0] ID: {id(original_tuple[0])}")
    print(f"deep_tuple[0] ID: {id(deep_tuple[0])}")

    # 修改原始元组的可变元素
    original_tuple[0][0] = 100
    print(f"\n修改后原始元组: {original_tuple}")
    print(f"修改后浅拷贝元组: {shallow_tuple}")
    print(f"修改后深拷贝元组: {deep_tuple}")


if __name__ == "__main__":
    print("深拷贝与浅拷贝演示")
    print("=" * 60)

    demonstrate_shallow_copy()
    demonstrate_deep_copy()
    demonstrate_custom_class()
    demonstrate_copy_methods()
    demonstrate_performance()
    test_copy_with_immutables()

    print("\n" + "=" * 60)
    print("总结:")
    print("1. 赋值 (=): 创建引用，共享同一对象")
    print("2. 浅拷贝 (copy.copy): 创建新对象，但嵌套对象共享")
    print("3. 深拷贝 (copy.deepcopy): 完全复制，包括所有嵌套对象")
    print("4. 性能: 深拷贝比浅拷贝慢得多，特别是对于复杂对象")
    print("5. 不可变对象: 包含可变元素的不可变对象也需要深拷贝")
    print("6. 循环引用: deepcopy能正确处理循环引用")
    print("7. 自定义类: 可以通过实现__deepcopy__方法自定义深拷贝行为")
