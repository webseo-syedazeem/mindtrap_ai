with open(r'D:\mindtrap_ai-main\lib\main.dart', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update DailyPuzzleScreen layout so DailyPuzzleHeader is inside SingleChildScrollView
old_daily_layout = """                            DailyPuzzleTopHud(
                              canPop: canPop,
                              streak: streak,
                              isSolved: solvedToday,
                              onBack: () => Navigator.of(context).maybePop(),
                            ),
                            const SizedBox(height: 20),
                            DailyPuzzleHeader(isSolved: solvedToday, streak: streak),
                            const SizedBox(height: 18),
                      Expanded(
                        child: LevelEntranceTransition(
                          child: SingleChildScrollView(
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.stretch,
                              children: [
                                const SizedBox(height: 6),
                                PuzzleQuestionCard(
                                  question: dailyPuzzle.question,
                                  showBrandPill: false,
                                  theme: dailyTheme,
                                ),"""

new_daily_layout = """                            DailyPuzzleTopHud(
                              canPop: canPop,
                              streak: streak,
                              isSolved: solvedToday,
                              onBack: () => Navigator.of(context).maybePop(),
                            ),
                            const SizedBox(height: 12),
                      Expanded(
                        child: LevelEntranceTransition(
                          child: SingleChildScrollView(
                            physics: const BouncingScrollPhysics(),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.stretch,
                              children: [
                                DailyPuzzleHeader(isSolved: solvedToday, streak: streak),
                                const SizedBox(height: 16),
                                PuzzleQuestionCard(
                                  question: dailyPuzzle.question,
                                  showBrandPill: false,
                                  theme: dailyTheme,
                                ),"""

assert old_daily_layout in content, "old_daily_layout not found"
content = content.replace(old_daily_layout, new_daily_layout, 1)

# 2. Update PuzzleAnswerButton
old_puzzle_btn = """                child: AnimatedContainer(
                  height: 64,
                  duration: const Duration(milliseconds: 280),
                  curve: Curves.easeOutCubic,
                  padding: const EdgeInsets.symmetric(horizontal: 24),
                  decoration: BoxDecoration(
                    color: isCorrectFeedback
                        ? null
                        : isWrongFeedback
                        ? const Color(0xD1FFF0F0)
                        : baseColor,
                    gradient: isCorrectFeedback
                        ? const LinearGradient(
                            begin: Alignment.topLeft,
                            end: Alignment.bottomRight,
                            colors: [
                              Color(0xFF47E6A1),
                              Color(0xFF35D6A3),
                              Color(0xFF20C997),
                            ],
                            stops: [0, 0.45, 1],
                          )
                        : null,
                    borderRadius: BorderRadius.circular(22),
                    border: isCorrectFeedback
                        ? Border.all(color: const Color(0xFF20C997), width: 2)
                        : isWrongFeedback
                        ? Border.all(color: const Color(0xFFE53935), width: 2)
                        : Border.all(
                            color: activeTheme.accent.withAlpha(210),
                            width: 2,
                          ),
                    boxShadow: [
                      BoxShadow(
                        color: isCorrectFeedback
                            ? const Color(0x4725D6A3)
                            : isWrongFeedback
                            ? const Color(0x14F04438)
                            : isFeedback
                            ? const Color(0x332178BA)
                            : activeTheme.shadow.withAlpha(45),
                        blurRadius: isCorrectFeedback
                            ? 20
                            : isWrongFeedback
                            ? 14
                            : 7,
                        offset: Offset(
                          0,
                          isCorrectFeedback
                              ? 8
                              : isWrongFeedback
                              ? 4
                              : 3,
                        ),
                      ),
                    ],
                  ),
                  child: Row(
                    children: [
                          SizedBox(
                            width: 40,
                            height: 40,
                            child: Center(
                              child: Container(
                                width: letterBadgeSize,
                                height: letterBadgeSize,
                                alignment: Alignment.center,
                                decoration: BoxDecoration(
                                  shape: BoxShape.circle,
                                  color: isCorrectFeedback
                                      ? Colors.white.withAlpha(191)
                                      : isWrongFeedback
                                      ? const Color(0x29F04438)
                                      : null,
                                  gradient: isCorrectFeedback || isWrongFeedback
                                      ? null
                                      : LinearGradient(
                                          begin: Alignment.topLeft,
                                          end: Alignment.bottomRight,
                                          colors: [
                                            activeTheme.accent,
                                            activeTheme.accentDark,
                                          ],
                                        ),
                                  boxShadow:
                                      isCorrectFeedback || isWrongFeedback
                                      ? [
                                          BoxShadow(
                                            color: Colors.white.withAlpha(89),
                                            blurRadius: 2,
                                            offset: const Offset(0, 1),
                                            blurStyle: BlurStyle.inner,
                                          ),
                                          if (isCorrectFeedback)
                                            const BoxShadow(
                                              color: Color(0x0F000000),
                                              blurRadius: 6,
                                              offset: Offset(0, 2),
                                            ),
                                        ]
                                      : null,
                                ),
                                child: Text(
                                  letter,
                                  style: TextStyle(
                                    fontFamily: 'Roboto',
                                    fontSize: 18,
                                    fontWeight: FontWeight.w900,
                                    color: isCorrectFeedback
                                        ? const Color(0xFF1CC282)
                                        : isWrongFeedback
                                        ? const Color(0xFFD92D20)
                                        : Colors.white,
                                  ),
                                ),
                              ),
                            ),
                          ),
                          const SizedBox(width: 26),
                          Expanded(
                            child: Text(
                              widget.label,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: TextStyle(
                                fontFamily: 'Roboto',
                                fontSize: 17,
                                fontWeight: optionFontWeight,
                                letterSpacing: 0,
                                color: labelColor,
                              ),
                            ),
                          ),
                          AnimatedSwitcher(
                            duration: const Duration(milliseconds: 220),
                            child: widget.trailingIcon == null
                                ? const SizedBox(
                                    key: ValueKey('empty'),
                                    width: 20,
                                    height: 24,
                                  )
                                : Icon(
                                    widget.trailingIcon,
                                    key: ValueKey(widget.trailingIcon),
                                    size: isCorrectFeedback ? 20 : 24,
                                    color: isWrongFeedback
                                        ? const Color(0xFFD92D20)
                                        : Colors.white,
                                  ),
                          ),
                        ],
                      ),
                    ),"""

new_puzzle_btn = """                child: AnimatedContainer(
                  constraints: const BoxConstraints(minHeight: 64),
                  duration: const Duration(milliseconds: 280),
                  curve: Curves.easeOutCubic,
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
                  decoration: BoxDecoration(
                    color: isCorrectFeedback
                        ? null
                        : isWrongFeedback
                        ? const Color(0xD1FFF0F0)
                        : baseColor,
                    gradient: isCorrectFeedback
                        ? const LinearGradient(
                            begin: Alignment.topLeft,
                            end: Alignment.bottomRight,
                            colors: [
                              Color(0xFF47E6A1),
                              Color(0xFF35D6A3),
                              Color(0xFF20C997),
                            ],
                            stops: [0, 0.45, 1],
                          )
                        : null,
                    borderRadius: BorderRadius.circular(22),
                    border: isCorrectFeedback
                        ? Border.all(color: const Color(0xFF20C997), width: 2)
                        : isWrongFeedback
                        ? Border.all(color: const Color(0xFFE53935), width: 2)
                        : Border.all(
                            color: activeTheme.accent.withAlpha(210),
                            width: 2,
                          ),
                    boxShadow: [
                      BoxShadow(
                        color: isCorrectFeedback
                            ? const Color(0x4725D6A3)
                            : isWrongFeedback
                            ? const Color(0x14F04438)
                            : isFeedback
                            ? const Color(0x332178BA)
                            : activeTheme.shadow.withAlpha(45),
                        blurRadius: isCorrectFeedback
                            ? 20
                            : isWrongFeedback
                            ? 14
                            : 7,
                        offset: Offset(
                          0,
                          isCorrectFeedback
                              ? 8
                              : isWrongFeedback
                              ? 4
                              : 3,
                        ),
                      ),
                    ],
                  ),
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.center,
                    children: [
                          SizedBox(
                            width: 40,
                            height: 40,
                            child: Center(
                              child: Container(
                                width: letterBadgeSize,
                                height: letterBadgeSize,
                                alignment: Alignment.center,
                                decoration: BoxDecoration(
                                  shape: BoxShape.circle,
                                  color: isCorrectFeedback
                                      ? Colors.white.withAlpha(191)
                                      : isWrongFeedback
                                      ? const Color(0x29F04438)
                                      : null,
                                  gradient: isCorrectFeedback || isWrongFeedback
                                      ? null
                                      : LinearGradient(
                                          begin: Alignment.topLeft,
                                          end: Alignment.bottomRight,
                                          colors: [
                                            activeTheme.accent,
                                            activeTheme.accentDark,
                                          ],
                                        ),
                                  boxShadow:
                                      isCorrectFeedback || isWrongFeedback
                                      ? [
                                          BoxShadow(
                                            color: Colors.white.withAlpha(89),
                                            blurRadius: 2,
                                            offset: const Offset(0, 1),
                                            blurStyle: BlurStyle.inner,
                                          ),
                                          if (isCorrectFeedback)
                                            const BoxShadow(
                                              color: Color(0x0F000000),
                                              blurRadius: 6,
                                              offset: Offset(0, 2),
                                            ),
                                        ]
                                      : null,
                                ),
                                child: Text(
                                  letter,
                                  style: TextStyle(
                                    fontFamily: 'Roboto',
                                    fontSize: 18,
                                    fontWeight: FontWeight.w900,
                                    color: isCorrectFeedback
                                        ? const Color(0xFF1CC282)
                                        : isWrongFeedback
                                        ? const Color(0xFFD92D20)
                                        : Colors.white,
                                  ),
                                ),
                              ),
                            ),
                          ),
                          const SizedBox(width: 14),
                          Expanded(
                            child: Padding(
                              padding: const EdgeInsets.symmetric(vertical: 2),
                              child: Text(
                                widget.label,
                                softWrap: true,
                                style: TextStyle(
                                  fontFamily: 'Roboto',
                                  fontSize: 16,
                                  height: 1.25,
                                  fontWeight: optionFontWeight,
                                  letterSpacing: 0,
                                  color: labelColor,
                                ),
                              ),
                            ),
                          ),
                          if (widget.trailingIcon != null) ...[
                            const SizedBox(width: 8),
                            AnimatedSwitcher(
                              duration: const Duration(milliseconds: 220),
                              child: Icon(
                                widget.trailingIcon,
                                key: ValueKey(widget.trailingIcon),
                                size: isCorrectFeedback ? 20 : 24,
                                color: isWrongFeedback
                                    ? const Color(0xFFD92D20)
                                    : Colors.white,
                              ),
                            ),
                          ],
                        ],
                      ),
                    ),"""

assert old_puzzle_btn in content, "old_puzzle_btn not found"
content = content.replace(old_puzzle_btn, new_puzzle_btn, 1)

# 3. Update AnswerButton
old_ans_btn = """        child: SizedBox(
          height: 54,
          child: AnimatedContainer(
            duration: const Duration(milliseconds: 340),
            curve: Curves.easeOutCubic,
            decoration: BoxDecoration(
              color: widget.backgroundColor,
              borderRadius: BorderRadius.circular(16),
              boxShadow: [
                BoxShadow(
                  color: const Color(
                    0x553D35D8,
                  ).withAlpha(widget.isEnabled ? 85 : 28),
                  blurRadius: widget.isEnabled ? 12 : 5,
                  offset: Offset(0, widget.isEnabled ? 5 : 2),
                ),
              ],
            ),
            child: Material(
              color: Colors.transparent,
              child: InkWell(
                onTap: widget.isEnabled ? handleTap : null,
                borderRadius: BorderRadius.circular(16),
                child: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 18),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      const SizedBox(width: 30),
                      Expanded(
                        child: Text(
                          widget.label,
                          textAlign: TextAlign.center,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(
                            color: Colors.white,
                            fontSize: 20,
                            fontWeight: FontWeight.w800,
                            letterSpacing: 0,
                          ),
                        ),
                      ),
                      SizedBox(
                        width: 30,
                        child: AnimatedSwitcher(
                          duration: const Duration(milliseconds: 260),
                          reverseDuration: const Duration(milliseconds: 180),
                          switchInCurve: Curves.easeOutCubic,
                          switchOutCurve: Curves.easeInCubic,
                          transitionBuilder: (child, animation) {
                            return FadeTransition(
                              opacity: animation,
                              child: ScaleTransition(
                                scale: Tween<double>(
                                  begin: 0.76,
                                  end: 1,
                                ).animate(animation),
                                child: child,
                              ),
                            );
                          },
                          child: widget.icon == null
                              ? const SizedBox(
                                  key: ValueKey('empty-icon'),
                                  width: 30,
                                  height: 22,
                                )
                              : Icon(
                                  widget.icon,
                                  key: ValueKey(widget.icon),
                                  size: 22,
                                  color: Colors.white,
                                ),
                        ),
                      ),
                    ],
                  ),
                ),
              ),
            ),
          ),
        ),"""

new_ans_btn = """        child: ConstrainedBox(
          constraints: const BoxConstraints(minHeight: 54),
          child: AnimatedContainer(
            duration: const Duration(milliseconds: 340),
            curve: Curves.easeOutCubic,
            decoration: BoxDecoration(
              color: widget.backgroundColor,
              borderRadius: BorderRadius.circular(16),
              boxShadow: [
                BoxShadow(
                  color: const Color(
                    0x553D35D8,
                  ).withAlpha(widget.isEnabled ? 85 : 28),
                  blurRadius: widget.isEnabled ? 12 : 5,
                  offset: Offset(0, widget.isEnabled ? 5 : 2),
                ),
              ],
            ),
            child: Material(
              color: Colors.transparent,
              child: InkWell(
                onTap: widget.isEnabled ? handleTap : null,
                borderRadius: BorderRadius.circular(16),
                child: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                  child: Row(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      const SizedBox(width: 12),
                      Expanded(
                        child: Text(
                          widget.label,
                          textAlign: TextAlign.center,
                          softWrap: true,
                          style: const TextStyle(
                            color: Colors.white,
                            fontSize: 18,
                            height: 1.25,
                            fontWeight: FontWeight.w800,
                            letterSpacing: 0,
                          ),
                        ),
                      ),
                      if (widget.icon != null) ...[
                        const SizedBox(width: 8),
                        AnimatedSwitcher(
                          duration: const Duration(milliseconds: 260),
                          reverseDuration: const Duration(milliseconds: 180),
                          switchInCurve: Curves.easeOutCubic,
                          switchOutCurve: Curves.easeInCubic,
                          transitionBuilder: (child, animation) {
                            return FadeTransition(
                              opacity: animation,
                              child: ScaleTransition(
                                scale: Tween<double>(
                                  begin: 0.76,
                                  end: 1,
                                ).animate(animation),
                                child: child,
                              ),
                            );
                          },
                          child: Icon(
                            widget.icon,
                            key: ValueKey(widget.icon),
                            size: 22,
                            color: Colors.white,
                          ),
                        ),
                      ],
                    ],
                  ),
                ),
              ),
            ),
          ),
        ),"""

assert old_ans_btn in content, "old_ans_btn not found"
content = content.replace(old_ans_btn, new_ans_btn, 1)

with open(r'D:\mindtrap_ai-main\lib\main.dart', 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully updated lib/main.dart!")
