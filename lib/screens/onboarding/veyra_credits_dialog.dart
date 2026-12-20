import 'package:anymex/constants/branding.dart';
import 'package:flutter/material.dart';
import 'package:url_launcher/url_launcher.dart';

/// Shows the Veyra credits popup every time the app opens.
///
/// Credits: JohnThe3rd, @naaepx on X, and Kyuuuz for the design.
Future<bool> showVeyraCreditsDialog(BuildContext context) async {
  await showDialog<void>(
    context: context,
    barrierDismissible: true,
    barrierColor: Colors.black.withValues(alpha: 0.78),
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
              colors: [Color(0xFF121118), VeyraBranding.black],
            ),
            borderRadius: BorderRadius.circular(24),
            border: Border.all(
              color: VeyraBranding.violet.withValues(alpha: 0.38),
            ),
            boxShadow: [
              BoxShadow(
                color: VeyraBranding.violet.withValues(alpha: 0.28),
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
            borderRadius: BorderRadius.circular(24),
            child: SingleChildScrollView(
              child: Padding(
                padding: const EdgeInsets.fromLTRB(24, 28, 24, 22),
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Container(
                      width: 104,
                      height: 104,
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(24),
                        border: Border.all(
                          color: Colors.white.withValues(alpha: 0.08),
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
                        'assets/images/logo.png',
                        fit: BoxFit.cover,
                      ),
                    ),
                    const SizedBox(height: 18),
                    const Text(
                      'VEYRA',
                      style: TextStyle(
                        fontFamily: 'Linotte',
                        fontSize: 30,
                        fontWeight: FontWeight.w800,
                        color: VeyraBranding.textPrimary,
                        letterSpacing: 5.0,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      VeyraBranding.tagline,
                      style: const TextStyle(
                        fontFamily: 'Linotte',
                        fontSize: 10,
                        fontWeight: FontWeight.w700,
                        color: VeyraBranding.textSecondary,
                        letterSpacing: 2.6,
                      ),
                    ),
                    const SizedBox(height: 20),
                    Container(
                      width: double.infinity,
                      padding: const EdgeInsets.all(16),
                      decoration: BoxDecoration(
                        color: VeyraBranding.surface,
                        borderRadius: BorderRadius.circular(18),
                        border: Border.all(
                          color: Colors.white.withValues(alpha: 0.07),
                        ),
                      ),
                      child: Column(
                        children: [
                          const Row(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              Icon(
                                Icons.auto_awesome_rounded,
                                size: 14,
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
                          const SizedBox(height: 12),
                          _creditLine(
                            Icons.palette_rounded,
                            'Thank you to Kyuuuz for the design 💗',
                          ),
                          const SizedBox(height: 8),
                          _creditLine(
                            Icons.favorite_rounded,
                            'Thank you to JohnThe3rd 💗',
                          ),
                          const SizedBox(height: 12),
                          const Text(
                            'Created by @JohnThe3rd-naaep',
                            textAlign: TextAlign.center,
                            style: TextStyle(
                              fontFamily: 'Linotte',
                              fontSize: 12.5,
                              fontWeight: FontWeight.w700,
                              color: VeyraBranding.textPrimary,
                            ),
                          ),
                          const SizedBox(height: 2),
                          const Text(
                            'Updates on X · ${VeyraBranding.xHandle}',
                            textAlign: TextAlign.center,
                            style: TextStyle(
                              fontFamily: 'Linotte',
                              fontSize: 12,
                              fontWeight: FontWeight.w600,
                              color: VeyraBranding.violetSoft,
                            ),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 20),
                    Container(
                      decoration: BoxDecoration(
                        gradient: const LinearGradient(
                          colors: [
                            VeyraBranding.violetDeep,
                            VeyraBranding.violetBright,
                            Color(0xFFA78BFA),
                          ],
                          begin: Alignment.topLeft,
                          end: Alignment.bottomRight,
                        ),
                        borderRadius: BorderRadius.circular(14),
                        border: Border.all(
                          color: Colors.white.withValues(alpha: 0.16),
                        ),
                        boxShadow: [
                          BoxShadow(
                            color: VeyraBranding.violet.withValues(alpha: 0.35),
                            blurRadius: 16,
                            offset: const Offset(0, 6),
                          ),
                        ],
                      ),
                      child: ElevatedButton.icon(
                        onPressed: _openX,
                        icon: const Icon(
                          Icons.alternate_email_rounded,
                          size: 18,
                          color: Colors.white,
                        ),
                        label: const Text('Follow @naaepx on X'),
                        style: ElevatedButton.styleFrom(
                          backgroundColor: Colors.transparent,
                          shadowColor: Colors.transparent,
                          foregroundColor: Colors.white,
                          minimumSize: const Size.fromHeight(48),
                          elevation: 0,
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(14),
                          ),
                          textStyle: const TextStyle(
                            fontFamily: 'Linotte',
                            fontSize: 14.5,
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                      ),
                    ),
                    const SizedBox(height: 10),
                    SizedBox(
                      width: double.infinity,
                      height: 48,
                      child: OutlinedButton(
                        onPressed: () => Navigator.of(context).pop(),
                        style: OutlinedButton.styleFrom(
                          backgroundColor: VeyraBranding.surface,
                          foregroundColor: VeyraBranding.violetLavender,
                          side: BorderSide(
                            color: Colors.white.withValues(alpha: 0.10),
                          ),
                          textStyle: const TextStyle(
                            fontFamily: 'Linotte',
                            fontSize: 14.5,
                            fontWeight: FontWeight.w600,
                          ),
                          shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(14),
                          ),
                        ),
                        child: const Text('Continue to Veyra'),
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

  Widget _creditLine(IconData icon, String text) {
    return Row(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        Icon(icon, size: 13, color: VeyraBranding.violetSoft),
        const SizedBox(width: 8),
        Flexible(
          child: Text(
            text,
            textAlign: TextAlign.center,
            style: const TextStyle(
              fontFamily: 'Linotte',
              fontSize: 13.5,
              fontWeight: FontWeight.w600,
              color: VeyraBranding.textPrimary,
            ),
          ),
        ),
      ],
    );
  }
}
