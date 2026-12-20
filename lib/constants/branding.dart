import 'package:flutter/material.dart';

/// Central place for the Veyra branding.
///
/// Palette mirrors the Veyra SwiftUI theme: a deep near-black canvas
/// (#07060B) with violet highlights (#7C5CFF), flat neutral cards and a
/// restrained violet accent ramp (lilac for labels, lavender for buttons).
class VeyraBranding {
  VeyraBranding._();

  static const String appName = 'Veyra';
  static const String tagline = 'STREAM LIBRARY';

  // Credits.
  static const String maintainer = 'JohnThe3rd';
  static const String xHandle = '@naaepx';
  static const String xUrl = 'https://x.com/naaepx';
  static const String githubUrl = 'https://github.com/JohnThe3rd-naaep/Veyra-App';

  // Violet accent ramp (mirrors Color.vPurple / vVeyra / vLilac / vLavender).
  static const Color violet = Color(0xFF7C5CFF);
  static const Color violetBright = Color(0xFF8B6DFF);
  static const Color violetDeep = Color(0xFF6D4DF2);
  static const Color violetSoft = Color(0xFFB7A2FF);
  static const Color violetLavender = Color(0xFFE4DDFF);

  // Neutral deep-purple surfaces (mirrors vBackground / vSurface / vSurfaceHigh).
  static const Color black = Color(0xFF07060B);
  static const Color surfaceLift = Color(0xFF0C0B12);
  static const Color surfaceLow = Color(0xFF07060B);
  static const Color surface = Color(0xFF121118);
  static const Color surfaceHigh = Color(0xFF1A1822);
  static const Color surfaceHighest = Color(0xFF221F2C);

  // Text ramp.
  static const Color textPrimary = Color(0xFFF4F2FA);
  static const Color textSecondary = Color(0xFFA7A1B8);
  static const Color textTertiary = Color(0xFF6F6A80);

  // Status colours.
  static const Color success = Color(0xFF3DD68C);
  static const Color danger = Color(0xFFFB7185);
  static const Color gold = Color(0xFFF5C451);
  static const Color info = Color(0xFF60A5FA);

  // Hairline borders.
  static const Color stroke = Color(0x12FFFFFF);
  static const Color strokeStrong = Color(0x6B8B6DFF);
}
