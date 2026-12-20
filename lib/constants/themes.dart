import 'package:anymex/constants/branding.dart';
import 'package:flutter/material.dart';
import 'package:flutter/cupertino.dart';

const Color seedColor = VeyraBranding.violet;

/// Builds the dark scheme used across Veyra: a violet accent (#7C5CFF) on a
/// near-black #07060B canvas with flat neutral cards (#121118) and a soft
/// lilac/lavender text ramp — the same look as the Veyra iOS app.
ColorScheme darkSchemeFromSeed(
  Color seed, {
  DynamicSchemeVariant variant = DynamicSchemeVariant.tonalSpot,
}) {
  final base = ColorScheme.fromSeed(
    seedColor: seed,
    brightness: Brightness.dark,
    dynamicSchemeVariant: variant,
  );
  return base.copyWith(
    primary: VeyraBranding.violet,
    onPrimary: Colors.white,
    primaryContainer: VeyraBranding.violetDeep,
    onPrimaryContainer: VeyraBranding.violetLavender,
    secondary: VeyraBranding.violetSoft,
    onSecondary: VeyraBranding.black,
    secondaryContainer: VeyraBranding.surfaceHigh,
    onSecondaryContainer: VeyraBranding.violetLavender,
    tertiary: VeyraBranding.violetLavender,
    onTertiary: VeyraBranding.black,
    surface: VeyraBranding.surfaceLow,
    onSurface: VeyraBranding.textPrimary,
    onSurfaceVariant: VeyraBranding.textSecondary,
    outline: VeyraBranding.textTertiary,
    outlineVariant: VeyraBranding.surfaceHigh,
    error: VeyraBranding.danger,
    onError: VeyraBranding.black,
    surfaceContainerLowest: VeyraBranding.black,
    surfaceContainerLow: VeyraBranding.surfaceLift,
    surfaceContainer: VeyraBranding.surface,
    surfaceContainerHigh: VeyraBranding.surfaceHigh,
    surfaceContainerHighest: VeyraBranding.surfaceHighest,
  );
}

ThemeData lightMode = ThemeData(
  useMaterial3: true,
  fontFamily: 'Linotte',
  brightness: Brightness.light,
  scaffoldBackgroundColor:
      ColorScheme.fromSeed(brightness: Brightness.light, seedColor: seedColor)
          .surface,
  colorScheme: ColorScheme.fromSeed(
    seedColor: seedColor,
    brightness: Brightness.light,
  ),
  textSelectionTheme: TextSelectionThemeData(
    cursorColor: seedColor,
    selectionColor: seedColor.withValues(alpha: 0.35),
    selectionHandleColor: seedColor,
  ),
  pageTransitionsTheme: PageTransitionsTheme(
    builders: {
      for (var platform in TargetPlatform.values)
        platform: const CupertinoPageTransitionsBuilder(),
    },
  ),
  textTheme: const TextTheme(
    bodyLarge: TextStyle(color: Colors.black),
    bodyMedium: TextStyle(color: Colors.black),
    titleLarge: TextStyle(
        color: Colors.black, fontWeight: FontWeight.bold, fontSize: 24),
    bodySmall: TextStyle(color: Colors.white, fontSize: 12),
  ),
  inputDecorationTheme: InputDecorationTheme(
    filled: true,
    fillColor: Colors.grey.shade300,
    hintStyle: TextStyle(color: Colors.grey.shade600),
    prefixIconColor: Colors.grey.shade700,
    suffixIconColor: Colors.grey.shade700,
    border: OutlineInputBorder(
      borderRadius: BorderRadius.circular(12),
      borderSide: BorderSide.none,
    ),
  ),
  buttonTheme: const ButtonThemeData(
    buttonColor: seedColor,
    textTheme: ButtonTextTheme.primary,
  ),
  elevatedButtonTheme: ElevatedButtonThemeData(
    style: ElevatedButton.styleFrom(
      foregroundColor: Colors.white,
      backgroundColor: seedColor,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(5),
      ),
    ),
  ),
  iconTheme: const IconThemeData(
    color: Colors.black,
    size: 24,
  ),
  floatingActionButtonTheme: const FloatingActionButtonThemeData(
    backgroundColor: seedColor,
    foregroundColor: Colors.white,
  ),
);

ThemeData darkMode = ThemeData(
  useMaterial3: true,
  fontFamily: 'Linotte',
  brightness: Brightness.dark,
  scaffoldBackgroundColor: VeyraBranding.black,
  canvasColor: VeyraBranding.black,
  colorScheme: darkSchemeFromSeed(seedColor),
  textSelectionTheme: TextSelectionThemeData(
    cursorColor: seedColor,
    selectionColor: seedColor.withValues(alpha: 0.35),
    selectionHandleColor: seedColor,
  ),
  textTheme: const TextTheme(
    bodyLarge: TextStyle(color: Colors.white),
    bodyMedium: TextStyle(color: Colors.white),
    titleLarge: TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
    bodySmall: TextStyle(color: Colors.grey, fontSize: 12),
  ),
  pageTransitionsTheme: PageTransitionsTheme(
    builders: {
      for (var platform in TargetPlatform.values)
        platform: const CupertinoPageTransitionsBuilder(),
    },
  ),
  inputDecorationTheme: InputDecorationTheme(
    filled: true,
    fillColor: Colors.grey.shade900,
    hintStyle: TextStyle(color: Colors.grey.shade400),
    prefixIconColor: Colors.grey.shade500,
    suffixIconColor: Colors.grey.shade500,
    border: OutlineInputBorder(
      borderRadius: BorderRadius.circular(12),
      borderSide: BorderSide.none,
    ),
  ),
  buttonTheme: const ButtonThemeData(
    buttonColor: seedColor,
    textTheme: ButtonTextTheme.primary,
  ),
  elevatedButtonTheme: ElevatedButtonThemeData(
    style: ElevatedButton.styleFrom(
      foregroundColor: Colors.white,
      backgroundColor: seedColor,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(5),
      ),
    ),
  ),
  iconTheme: const IconThemeData(
    color: Colors.white,
    size: 24,
  ),
  floatingActionButtonTheme: const FloatingActionButtonThemeData(
    backgroundColor: seedColor,
    foregroundColor: Colors.white,
  ),
);
