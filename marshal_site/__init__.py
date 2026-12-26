import sys

try:
    import pymysql

    pymysql.version_info = (2, 2, 1, 'final', 0)
    pymysql.__version__ = '2.2.1'
    pymysql.install_as_MySQLdb()
except ImportError:
    pass

if sys.version_info >= (3, 14):
    from django.template.context import BaseContext

    def _base_context_copy(self):
        duplicate = object.__new__(self.__class__)
        duplicate.__dict__.update(self.__dict__)
        duplicate.dicts = self.dicts[:]
        return duplicate

    BaseContext.__copy__ = _base_context_copy
