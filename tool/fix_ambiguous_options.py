"""Removes answer options that were also valid answers, in every language bank.

All banks except Urdu are parallel translations of en.json, so a bad option is
replaced by an option of another question that is already translated in that
same bank: SWAPS[question id] = {option index: (source id, source index)}.
Urdu has its own wording, so its replacements are written out in UR.
Safe to run again: source options are never themselves replaced.
"""
import glob
import json
import os

SWAPS = {
    8: {1: (17, 0), 2: (22, 3)},
    11: {2: (29, 3), 3: (28, 1)},
    12: {2: (109, 3), 3: (109, 2)},
    13: {1: (20, 1), 2: (4, 2)},
    14: {1: (143, 0), 2: (145, 0), 3: (137, 1)},
    15: {1: (55, 0), 2: (24, 1), 3: (45, 3)},
    17: {2: (150, 1)},
    18: {1: (47, 2), 2: (50, 1), 3: (24, 1)},
    20: {3: (24, 1)},
    23: {3: (50, 1)},
    25: {1: (146, 2)},
    28: {3: (29, 3)},
    29: {1: (11, 1)},
    30: {3: (137, 2)},
    31: {1: (149, 2), 2: (150, 1)},
    32: {1: (154, 0), 3: (140, 2)},
    34: {1: (154, 0)},
    39: {1: (157, 1)},
    40: {3: (10, 2)},
    44: {3: (146, 2)},
    53: {3: (65, 3)},
    56: {2: (52, 2), 3: (46, 3)},
    57: {1: (54, 2)},
    58: {1: (54, 2)},
    59: {1: (48, 1), 2: (48, 2), 3: (50, 2)},
    61: {3: (47, 2)},
    65: {1: (53, 2), 2: (49, 0)},
    67: {3: (73, 2)},
    107: {1: (115, 3)},
    108: {1: (109, 3), 2: (109, 2)},
    110: {3: (20, 2)},
    114: {1: (12, 0), 2: (12, 1), 3: (109, 2)},
    127: {1: (130, 2), 3: (140, 0)},
    128: {2: (60, 1)},
    131: {3: (130, 2)},
    134: {3: (145, 0)},
    137: {3: (138, 2)},
    140: {3: (139, 0)},
    142: {3: (141, 1)},
    144: {3: (138, 3)},
    146: {1: (134, 0), 3: (137, 2)},
    150: {3: (140, 0)},
}

# Two options were translated to the same word in one language only.
LANG_SWAPS = {
    'sd': {110: {2: (2, 3)}},
    'yo': {44: {2: (130, 2)}, 139: {2: (130, 2), 3: (140, 0)}, 143: {2: (141, 1)}},
}

UR = {
    3: {3: 'چمچ'},
    4: {2: 'مکان', 3: 'سڑک'},
    8: {1: 'آئینہ', 3: 'کتاب'},
    11: {2: 'لفٹ', 3: 'ہوائی جہاز'},
    12: {2: 'اس کے جوتے نئے تھے', 3: 'وہ گانا گا رہا تھا'},
    13: {1: 'گھوڑا', 2: 'زرافہ'},
    14: {1: 'جراب', 2: 'ٹوپی', 3: 'مفلر'},
    15: {1: 'کتا', 2: 'شیر', 3: 'مگرمچھ'},
    18: {1: 'الو', 2: 'مچھلی', 3: 'بلی'},
    19: {3: 'سوٹ کیس'},
    20: {1: 'گھوڑا', 2: 'بلی', 3: 'ہاتھی'},
    24: {1: 'کتا', 2: 'سائیکل'},
    25: {1: 'بانسری'},
    30: {3: 'پلاسٹک کی بالٹی'},
    31: {1: 'پانی', 2: 'فرنیچر', 3: 'ریت'},
    32: {2: 'بس'},
    33: {3: 'شادی کا بینڈ'},
    34: {1: 'بینک'},
    39: {1: 'آلو'},
    56: {2: 'پینگوئن'},
    58: {1: 'کنگرو'},
    59: {1: 'ڈولفن'},
    105: {1: 'قبرستان بند ہے'},
    107: {1: 'فرش میں سوراخ ہو جائے گا', 2: 'فرش ٹوٹ جائے گا', 3: 'فرش پگھل جائے گا'},
    108: {1: 'وہ بہت تیز چل رہے تھے', 2: 'رات کا وقت تھا', 3: 'سڑک خالی تھی'},
    114: {1: 'آدمی بہت لمبا تھا', 2: 'سڑک خالی تھی', 3: 'گاڑی نئی تھی'},
    115: {2: 'ٹرک پر نیا رنگ کر دیں'},
    120: {1: 'دونوں 10 کے', 3: 'دونوں 20 کے'},
    127: {1: 'ہتھوڑا', 3: 'میز'},
    137: {2: 'چھری', 3: 'جھاڑو'},
    142: {1: 'نقشہ'},
    152: {3: 'بانسری'},
}
UR_QUESTIONS = {
    34: 'شہر کی وہ کون سی عمارت ہے جس کے اندر سب سے زیادہ کہانیاں پائی جاتی ہیں؟',
    61: 'وہ کون سا جانور ہے جو منہ سے پانی پینے کے بجائے اپنی پیٹ کی جلد سے نمی جذب کرتا ہے؟',
    107: 'اگر ایک کچا انڈا 5 فٹ کی بلندی سے کنکریٹ کے ٹھوس فرش پر گرے تو فرش کا کیا ہوگا؟',
}


def main():
    for qid, swap in SWAPS.items():
        for src, idx in swap.values():
            assert idx not in SWAPS.get(src, {}), f'{qid}: source {src}.{idx} is itself replaced'
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'questions')
    problems = []
    for path in sorted(glob.glob(os.path.join(root, '*.json'))):
        lang = os.path.basename(path)[:-5]
        with open(path, encoding='utf-8', newline='') as f:
            raw = f.read()
        bank = json.loads(raw)
        by_id = {q['id']: q for q in bank}
        original = {q['id']: list(q['options']) for q in bank}

        def put(qid, idx, text):
            q = by_id[qid]
            if q['options'].index(q['correctAnswer']) == idx:
                raise ValueError(f'{lang} {qid}: would replace the correct answer')
            q['options'][idx] = text

        if lang == 'ur':
            for qid, changes in UR.items():
                for idx, text in changes.items():
                    put(qid, idx, text)
            for qid, text in UR_QUESTIONS.items():
                by_id[qid]['question'] = text
        else:
            swaps = list(SWAPS.items()) + list(LANG_SWAPS.get(lang, {}).items())
            for qid, changes in swaps:
                for idx, (src, sidx) in changes.items():
                    put(qid, idx, original[src][sidx])
            if lang != 'en':
                # "Which English word becomes shorter..." only works in English.
                by_id[37]['options'] = ['Short', 'Small', 'Tiny', 'Brief']
                by_id[37]['correctAnswer'] = 'Short'
            if lang == 'sw':
                # Was translated as "are you awake?", the same as a wrong option.
                by_id[7]['options'][0] = by_id[7]['correctAnswer'] = 'Je, umelala?'
            if lang == 'yo':
                by_id[535]['options'][2] = 'Owurọ Ọjọ Satide'

        for q in bank:
            opts = [o.strip().lower() for o in q['options']]
            if len(set(opts)) != 4 or q['correctAnswer'] not in q['options']:
                problems.append((lang, q['id'], q['options'], q['correctAnswer']))
        newline = '\r\n' if '\r\n' in raw else '\n'
        out = json.dumps(bank, ensure_ascii=False, indent=2).replace('\n', newline)
        if raw.endswith('\n'):
            out += newline
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(out)
    for p in problems:
        print('PROBLEM', *p)
    print('done,', len(problems), 'problems')


if __name__ == '__main__':
    main()
