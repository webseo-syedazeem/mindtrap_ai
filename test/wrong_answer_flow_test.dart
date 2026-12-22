import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mindtrap_ai/localization/app_language.dart';
import 'package:mindtrap_ai/localization/language_controller.dart';
import 'package:mindtrap_ai/main.dart';
import 'package:mindtrap_ai/services/language_question_service.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  Future<void> settle(WidgetTester tester, [int ms = 4000]) async {
    for (var t = 0; t < ms; t += 200) {
      await tester.pump(const Duration(milliseconds: 200));
    }
  }

  Future<void> openLevel(WidgetTester tester) async {
    await tester.pumpWidget(const SizedBox());
    await tester.pumpWidget(
      MaterialApp(
        home: Builder(
          builder: (context) => TextButton(
            onPressed: () => Navigator.of(context).push(
              MaterialPageRoute<void>(
                builder: (_) =>
                    const PuzzleScreen(stageIndex: 0, levelIndex: 0),
              ),
            ),
            child: const Text('OPEN'),
          ),
        ),
      ),
    );
    await tester.tap(find.text('OPEN'));
    await settle(tester, 1600);
  }

  Future<void> answer(WidgetTester tester, String text) async {
    final button = find.byWidgetPredicate(
      (w) => w is PuzzleAnswerButton && w.label == text,
    );
    await tester.ensureVisible(button);
    await tester.tap(button);
    await settle(tester);
  }

  testWidgets('wrong answer stops the game until the answer is bought',
      (tester) async {
    tester.view.physicalSize = const Size(1080, 2400);
    tester.view.devicePixelRatio = 2.4;
    addTearDown(tester.view.reset);
    SharedPreferences.setMockInitialValues({});
    await tester.runAsync(() async {
      await GameStorage.load();
      LanguageController.instance.init('en');
      await LanguageQuestionService.instance.loadLanguageBank('en');
    });
    GameStorage.coinBalance = kRevealAnswerCoinCost;
    final questions = LanguageQuestionService.instance
        .getQuestionsForLevel(globalLevel: 0, langCode: 'en');
    String wrong(PuzzleLevel q) =>
        q.options.firstWhere((o) => o != q.correctAnswer);

    await openLevel(tester);
    await answer(tester, questions[0].correctAnswer);
    expect(find.text(questions[1].question), findsOneWidget);
    await answer(tester, wrong(questions[1]));

    // Not paid: no retry, only back to home.
    expect(find.byType(WrongAnswerScreen), findsOneWidget);
    expect(find.text(tr('try_again')), findsNothing);
    await tester.ensureVisible(find.text(tr('back_to_home')));
    await tester.tap(find.text(tr('back_to_home')));
    await settle(tester, 1600);
    expect(find.text('OPEN'), findsOneWidget);

    // Survives an app restart and reopens directly on the locked WrongAnswerScreen
    // (cannot retry for free by going Back to Home!).
    GameStorage.levelResumePoints = {};
    GameStorage.levelPendingWrongAnswers = {};
    await tester.runAsync(GameStorage.load);
    GameStorage.coinBalance = kRevealAnswerCoinCost;
    await openLevel(tester);
    expect(find.byType(WrongAnswerScreen), findsOneWidget);
    expect(find.text(tr('try_again')), findsNothing);

    // Paid: the lock clears, the answer is shown, and the same question can be played again.
    await tester.tap(find.byType(LockedAnswerChoiceCard));
    await settle(tester);
    expect(GameStorage.coinBalance, 0);
    expect(GameStorage.pendingWrongAnswerFor(0, 0), isNull);
    expect(
      find.descendant(
        of: find.byType(WrongAnswerScreen),
        matching: find.text(questions[1].correctAnswer),
      ),
      findsOneWidget,
    );
    await tester.ensureVisible(find.text(tr('try_again')));
    await tester.tap(find.text(tr('try_again')));
    await settle(tester, 1600);
    expect(find.text(questions[1].question), findsOneWidget);

    // Finishing the level clears the resume point & wrong lock and keeps full stars.
    await answer(tester, questions[1].correctAnswer);
    await answer(tester, questions[2].correctAnswer);
    expect(GameStorage.resumeQuestionFor(0, 0), 0);
    expect(GameStorage.pendingWrongAnswerFor(0, 0), isNull);
    expect(GameStorage.starsForStageLevel(0, 0), 3);

    // Re-opening a cleared level enters read-only Review Mode with ZERO extra coins or score.
    final coinsAfterWin = GameStorage.coinBalance;
    final scoreAfterWin = GameStorage.runningScore;
    final correctAfterWin = GameStorage.totalCorrectAnswers;
    await openLevel(tester);
    expect(find.text(tr('review_mode_badge')), findsOneWidget);
    expect(find.text(questions[0].question), findsOneWidget);
    await tester.ensureVisible(find.text(tr('review_next')));
    await tester.tap(find.text(tr('review_next')));
    await settle(tester, 800);
    expect(find.text(questions[1].question), findsOneWidget);
    await tester.ensureVisible(find.text(tr('review_next')));
    await tester.tap(find.text(tr('review_next')));
    await settle(tester, 800);
    expect(find.text(questions[2].question), findsOneWidget);
    await tester.ensureVisible(find.text(tr('review_done')));
    await tester.tap(find.text(tr('review_done')));
    await settle(tester, 800);
    expect(GameStorage.coinBalance, coinsAfterWin);
    expect(GameStorage.runningScore, scoreAfterWin);
    expect(GameStorage.totalCorrectAnswers, correctAfterWin);

    await tester.pumpWidget(const SizedBox());
    await settle(tester, 6000);
  });
}
