import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:mindtrap_ai/services/language_question_service.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  String key(String answer) =>
      answer.replaceAll(RegExp(r'\([^)]*\)'), '').trim().toLowerCase();

  test('no two questions share an answer in any language', () {
    final files = Directory('assets/questions')
        .listSync()
        .whereType<File>()
        .where((f) => f.path.endsWith('.json'))
        .toList();
    expect(files.length, 56);
    for (final file in files) {
      final all = (jsonDecode(file.readAsStringSync()) as List)
          .map((e) => NativePuzzle.fromJson(e as Map<String, dynamic>))
          .toList();
      final kept = LanguageQuestionService.withoutRepeats(all);
      final answers = kept.map((p) => key(p.correctAnswer)).toList();
      expect(answers.toSet().length, answers.length, reason: file.path);
      expect(kept.length, greaterThan(900), reason: file.path);
    }
  });

  test('levels show every question once before any comes back', () async {
    final service = LanguageQuestionService.instance;
    for (final code in ['en', 'ur']) {
      final bank = await service.loadLanguageBank(code);
      expect(bank.any((p) => p.id == 25), isTrue);
      expect(bank.any((p) => p.id == 44), isFalse);
      final levels = bank.length ~/ 3;
      expect(levels, greaterThan(300));
      final answers = [
        for (var level = 0; level < levels; level++)
          for (final q in service.getQuestionsForLevel(
            globalLevel: level,
            langCode: code,
          ))
            key(q.correctAnswer),
      ];
      expect(answers.toSet().length, levels * 3, reason: code);
      // Easy questions first, tricky ones last; every level has questions.
      expect(answers.first, key(bank.first.correctAnswer));
      expect(bank.first.difficulty, QuestionDifficulty.easy);
      expect(
        service.getQuestionsForLevel(globalLevel: 999, langCode: code).length,
        3,
      );
    }
  });
}
