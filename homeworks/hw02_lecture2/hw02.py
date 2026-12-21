import csv
import json
import string


def format_report(rows):
	return '\n'.join(f'{name:<10}: {value:.4f}' for name, value in rows)


def normalize_tokens(text):
	text = text.lower().translate(str.maketrans('', '', string.punctuation))
	# сохраняем порядок первого появления слов
	return list(dict.fromkeys(text.split()))


def top_k(pairs, k):
	if k <= 0:
		return []
	return sorted(pairs, key=lambda pair: pair[1], reverse=True)[:k]


def group_by_length(words):
	groups = {}
	for word in words:
		groups.setdefault(len(word), []).append(word)
	return groups


def word_frequencies(text):
	frequencies = {}
	for word in text.split():
		frequencies[word] = frequencies.get(word, 0) + 1
	return frequencies


def common_words(freq_a, freq_b):
	return freq_a.keys() & freq_b.keys()


def save_and_load_json(data, path):
	with open(path, 'w', encoding='utf-8') as file:
		json.dump(data, file, indent=4, ensure_ascii=False)
	with open(path, 'r', encoding='utf-8') as file:
		return json.load(file)


def write_read_csv(rows, path):
	# newline убирает лишние пустые строки в csv на windows
	with open(path, 'w', encoding='utf-8', newline='') as file:
		csv.writer(file).writerows(rows)
	with open(path, 'r', encoding='utf-8', newline='') as file:
		return list(csv.reader(file))


def calculate(op, a, b):
	operations = {
		'+': lambda x, y: x + y,
		'-': lambda x, y: x - y,
		'*': lambda x, y: x * y,
		'/': lambda x, y: x / y,
		'**': lambda x, y: x ** y,
	}
	if op not in operations:
		raise ValueError(f'неизвестная операция: {op}')
	return operations[op](a, b)


def moving_average(values, window):
	if window <= 0 or window > len(values):
		return []
	averages = []
	for start in range(len(values) - window + 1):
		averages.append(sum(values[start:start + window]) / window)
	return averages


def first_n_odd(iterable, n):
	result = []
	iterator = iter(iterable)
	# останавливаемся сразу когда набрали нужное количество
	while len(result) < n:
		try:
			value = next(iterator)
		except StopIteration:
			break
		if value % 2 != 0:
			result.append(value)
	return result
