import 'dart:convert';
import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mindtrap_ai/localization/app_language.dart';
import 'package:mindtrap_ai/localization/language_controller.dart';
import 'package:mindtrap_ai/main.dart';
import 'package:mindtrap_ai/screens/map_your_mind_screen.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  SharedPreferences.setMockInitialValues({});

  final codes = AppStrings.supportedLanguages.map((l) => l.code).toList();

  tearDown(() => LanguageController.instance.init('en'));

  void usePhone(WidgetTester tester) {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
  }

  Widget app(Widget child) => MaterialApp(
        home: Directionality(
          textDirection: LanguageController.instance.directionality,
          child: child,
        ),
      );

  test('every bank has 4 different options and exactly one is the answer', () {
    final files = Directory('assets/questions')
        .listSync()
        .whereType<File>()
        .where((f) => f.path.endsWith('.json'))
        .toList();
    expect(files.length, 56);
    for (final file in files) {
      for (final item in jsonDecode(file.readAsStringSync()) as List) {
        final options = List<String>.from(item['options'] as List);
        final where = '${file.path} #${item['id']}';
        expect(
          options.map((o) => o.trim().toLowerCase()).toSet().length,
          4,
          reason: where,
        );
        expect(
          options.where((o) => o == item['correctAnswer']).length,
          1,
          reason: where,
        );
      }
    }
  });

  test('the candle question does not also accept a pencil', () {
    final bank =
        jsonDecode(File('assets/questions/ur.json').readAsStringSync()) as List;
    final candle = bank.firstWhere((q) => q['id'] == 4);
    expect(candle['correctAnswer'], 'موم بتی');
    expect(candle['options'], isNot(contains('پنسل')));
  });

  testWidgets('goal titles are never cut off in any language', (tester) async {
    usePhone(tester);
    for (final code in codes) {
      LanguageController.instance.init(code);
      await tester.pumpWidget(
        app(MapYourMindScreen(
          key: ValueKey(code),
          initialAge: '18-24',
          initialGender: 'Male',
        )),
      );
      await tester.pump(const Duration(seconds: 1));
      if (find.text(tr('improve_focus')).evaluate().isEmpty) {
        await tester.tap(find.text(tr('next')).first);
        await tester.pump(const Duration(seconds: 1));
      }
      for (final key in [
        'improve_focus',
        'boost_iq',
        'sharpen_memory',
        'solve_problems',
      ]) {
        final text = tester.widget<Text>(find.text(tr(key)).first);
        expect(text.maxLines, isNull, reason: '$code $key');
        expect(text.overflow, isNull, reason: '$code $key');
      }
      // The test font is much wider than a real one, so the step labels above
      // the cards can overflow here; only the goal titles are checked.
      tester.takeException();
    }
    await tester.pumpWidget(const SizedBox());
  });

  testWidgets('both answer cards have the same size in every language',
      (tester) async {
    usePhone(tester);
    for (final code in codes) {
      LanguageController.instance.init(code);
      await tester.pumpWidget(
        app(Stack(
          key: ValueKey(code),
          children: [
            WrongAnswerScreen(
              selectedAnswer: 'X',
              correctAnswer: 'Y',
              explanation: 'Z',
              isExiting: false,
              onContinue: () {},
              onBackToHome: () {},
            ),
          ],
        )),
      );
      await tester.pump(const Duration(seconds: 1));
      expect(
        tester.getSize(find.byType(LockedAnswerChoiceCard)),
        tester.getSize(find.byType(WrongAnswerChoiceCard)),
        reason: code,
      );
      expect(tester.takeException(), isNull, reason: code);
    }
    await tester.pumpWidget(const SizedBox());
  });
}
