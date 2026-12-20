import 'package:flutter/material.dart';

/// Central place for the Veyra fork's branding.
///
/// Veyra is a fork of AnymeX (https://github.com/RyanYuuki/AnymeX) by
/// JohnThe3rd. Keep the upstream credits intact: AnymeX is MIT licensed.
class VeyraBranding {
  VeyraBranding._();

  static const String appName = 'Veyra';
  static const String tagline = 'Anime & manga tracker';

  // Fork credits.
  static const String maintainer = 'JohnThe3rd';
  static const String xHandle = '@naaepx';
  static const String xUrl = 'https://x.com/naaepx';
  static const String githubUrl = 'https://github.com/JohnThe3rd-naaep/Veyra-App';
  static const String upstreamName = 'AnymeX';
  static const String upstreamAuthor = 'Ryan Yuuki';
  static const String upstreamUrl = 'https://github.com/RyanYuuki/AnymeX';

  /// Bump this string to show the credits popup again after an update.
  static const String creditsVersion = '1';

  // Purple / black highlight palette.
  static const Color violet = Color(0xFF7C5CFF);
  static const Color violetSoft = Color(0xFFC3AEFF);
  static const Color violetDeep = Color(0xFF5B34E8);
  static const Color black = Color(0xFF07060B);
  static const Color surfaceLow = Color(0xFF0E0B1A);
  static const Color surface = Color(0xFF141024);
  static const Color surfaceHigh = Color(0xFF1B1530);
  static const Color surfaceHighest = Color(0xFF231B3D);
}
