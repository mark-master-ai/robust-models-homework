import cmath
import copy
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction


def add_to_log(entry, log=None):
	# без переданного списка начинаем новый журнал
	if log is None:
		log = []
	log.append(entry)
	return log


def exact_sum(values):
	return sum((Fraction(value) for value in values), Fraction(0))


def round_money(amount, places=2):
	# переводим через строку чтобы не переносить погрешность float
	precision = Decimal('1').scaleb(-places)
	return Decimal(str(amount)).quantize(precision, rounding=ROUND_HALF_UP)


def active_flags(mask, names):
	return [name for i, name in enumerate(names) if mask & (1 << i)]


def independent_copy(matrix):
	return copy.deepcopy(matrix)


def complex_magnitudes(values):
	return [round(abs(value), 2) for value in values]


def count_passing(scores, threshold):
	return sum(score >= threshold for score in scores)


def to_all_bases(n):
	return (bin(n), hex(n), oct(n))


def floor_and_truncated_division(a, b):
	# делим целые числа без потери точности на больших значениях
	truncated = abs(a) // abs(b)
	if (a < 0) != (b < 0):
		truncated = -truncated
	return (a // b, truncated)


def filter_out_none(values):
	return [value for value in values if value is not None]
