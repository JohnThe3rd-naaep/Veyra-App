import 'package:anymex/constants/branding.dart';
import 'package:anymex/database/data_keys/keys.dart';
import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

/// Shows the Veyra credits popup once per [VeyraBranding.creditsVersion].
///
/// Credits: JohnThe3rd and @naaepx on X.
Future<bool> showVeyraCreditsDialog(BuildContext context) async {
  if (General.veyraCreditsSeenVersion.get<String>('') ==
      VeyraBranding.creditsVersion) {
    return false;
  }
  General.veyraCreditsSeenVersion.set(VeyraBranding.creditsVersion);
  await showDialog<void>(
    context: context,
    barrierDismissible: true,
    barrierColor: Colors.black.withValues(alpha: 0.74),
    builder: (dialogContext) => const _VeyraCreditsDialog(),
  );
  return true;
}

class _VeyraCreditsDialog extends StatelessWidget {
  const _VeyraCreditsDialog();

  Future<void> _openX() async {
    final uri = Uri.parse(VeyraBranding.xUrl);
    if (await canLaunchUrl(uri)) {
      await launchUrl(uri, mode: LaunchMode.externalApplication);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Dialog(
      backgroundColor: Colors.transparent,
      surfaceTintColor: Colors.transparent,
      elevation: 0,
      insetPadding: const EdgeInsets.symmetric(horizontal: 22, vertical: 24),
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 380),
        child: Container(
          decoration: BoxDecoration(
            gradient: const LinearGradient(
              begin: Alignment.topCenter,
              end: Alignment.bottomCenter,
              colors: [Color(0xFF1C1438), VeyraBranding.black],
            ),
            borderRadius: BorderRadius.circular(28),
            border: Border.all(
              color: VeyraBranding.violet.withValues(alpha: 0.45),
            ),
            boxShadow: [
              BoxShadow(
                color: VeyraBranding.violet.withValues(alpha: 0.35),
                blurRadius: 44,
                spreadRadius: 2,
              ),
              BoxShadow(
                color: Colors.black.withValues(alpha: 0.6),
                blurRadius: 24,
                offset: const Offset(0, 12),
              ),
            ],
          ),
          child: ClipRRect(
            borderRadius: BorderRadius.circular(28),
            child: SingleChildScrollView(
              child: Padding(
                padding: const EdgeInsets.fromLTRB(24, 28, 24, 22),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Container(
                      width: 112,
                      height: 112,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        color: const Color(0xFF0C0918),
                        border: Border.all(
                          color: VeyraBranding.violet.withValues(alpha: 0.55),
                          width: 1.5,
                        ),
                        boxShadow: [
                          BoxShadow(
                            color: VeyraBranding.violet.withValues(alpha: 0.45),
                            blurRadius: 28,
                          ),
                        ],
                      ),
                      clipBehavior: Clip.antiAlias,
                      child: Image.asset(
                        'assets/images/logo_transparent.webp',
                        fit: BoxFit.cover,
                      ),
                    ),
                    const SizedBox(height: 18),
                    const Text(
                      VeyraBranding.appName,
                      style: TextStyle(
                        fontFamily: 'Linotte',
                        fontSize: 30,
                        fontWeight: FontWeight.w800,
                        color: Colors.white,
                        letterSpacing: 0.6,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      VeyraBranding.tagline,
                      style: TextStyle(
                        fontFamily: 'Linotte',
                        fontSize: 13,
                        color: VeyraBranding.violetSoft.withValues(alpha: 0.85),
                        letterSpacing: 0.3,
                      ),
                    ),
                    const SizedBox(height: 20),
                    Container(
                      width: double.infinity,
                      padding: const EdgeInsets.symmetric(
                          horizontal: 16, vertical: 16),
                      decoration: BoxDecoration(
                        color: VeyraBranding.violet.withValues(alpha: 0.12),
                        borderRadius: BorderRadius.circular(18),
                        border: Border.all(
                          color: VeyraBranding.violet.withValues(alpha: 0.32),
                        ),
                      ),
                      child: Column(
                        children: [
                          const Row(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              Icon(
                                Icons.auto_awesome_rounded,
                                size: 15,
                                color: VeyraBranding.violetSoft,
                              ),
                              SizedBox(width: 6),
                              Text(
                                'CREDITS',
                                style: TextStyle(
                                  fontFamily: 'Linotte',
                                  fontSize: 11,
                                  fontWeight: FontWeight.w700,
                                  letterSpacing: 2.4,
                                  color: VeyraBranding.violetSoft,
                                ),
                              ),
                            ],
                          ),
                          const SizedBox(height: 10),
                          const Text(
                            'Credits to JohnThe3rd\nand @naaepx on X',
                            textAlign: TextAlign.center,
                            style: TextStyle(
                              fontFamily: 'Linotte',
                              fontSize: 18,
                              fontWeight: FontWeight.w700,
                              height: 1.3,
                              color: Colors.white,
                            ),
                          ),
                          const SizedBox(height: 8),
                          Text(
                            'Thanks for using Veyra. Follow along on X for updates.',
                            textAlign: TextAlign.center,
                            style: TextStyle(
                              fontFamily: 'Linotte',
                              fontSize: 12,
                              height: 1.35,
                              color: Colors.white.withValues(alpha: 0.62),
                            ),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 20),
                    SizedBox(
                      width: double.infinity,
                      height: 48,
                      child: ElevatedButton.icon(
                        onPressed: _openX,
                        icon: const Icon(Icons.alternate_email_rounded,
                            size: 18),
                        label: const Text('Follow @naaepx on X'),
                        style: ElevatedButton.styleFrom(
                          backgroundColor: VeyraBranding.violet,
                          foregroundColor: Colors.white,
                          elevation: 0,
                          textStyle: const TextStyle(
                            fontFamily: 'Linotte',
                            fontSize: 14,
                            fontWeight: FontWeight.w700,
                          ),
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(14),
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(height: 10),
                    SizedBox(
                      width: double.infinity,
                      height: 46,
                      child: OutlinedButton(
                        onPressed: () => Navigator.of(context).pop(),
                        style: OutlinedButton.styleFrom(
                          foregroundColor: Colors.white,
                          side: BorderSide(
                            color: Colors.white.withValues(alpha: 0.18),
                          ),
                          textStyle: const TextStyle(
                            fontFamily: 'Linotte',
                            fontSize: 14,
                            fontWeight: FontWeight.w600,
                          ),
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(14),
                          ),
                        ),
                        child: const Text('Continue'),
                      ),
                    ),
                    const SizedBox(height: 14),
                    Text(
                      'Forked from ${VeyraBranding.upstreamName} by ${VeyraBranding.upstreamAuthor}',
                      style: TextStyle(
                        fontFamily: 'Linotte',
                        fontSize: 11,
                        color: Colors.white.withValues(alpha: 0.45),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
