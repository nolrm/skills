# React Native checklist

Our own companion to `web-interface-guidelines.md` for Expo / React Native code. Same output
format: grouped by file, `file:line - issue -> fix`.

## Accessibility

- Icon-only `Pressable` / touchable needs `accessibilityLabel` and `accessibilityRole="button"`
- Pass `accessibilityState={{ disabled, selected, checked }}` to custom controls
- Decorative images and icons: `accessible={false}` or `importantForAccessibility="no"`
- Text scales with the system font size: layouts survive 1.3x and up; don't set
  `maxFontSizeMultiplier` below 1.3 or `allowFontScaling={false}` on body text
- Status changes that matter (saved, failed) are announced:
  `AccessibilityInfo.announceForAccessibility`

## Touch

- Hit area 44x44pt minimum (48dp on Android); use `hitSlop` when the visual is smaller
- Press feedback on every pressable: a `pressed` style or `android_ripple`
- No gesture-only actions: swipe actions also exist as a visible button or menu item
- Android hardware back closes modals and sheets before leaving the screen

## Forms and keyboard

- `TextInput` sets `keyboardType`, `autoComplete` / `textContentType`, `autoCapitalize`,
  `returnKeyType`; `secureTextEntry` for secrets
- Forms in a `ScrollView` use `keyboardShouldPersistTaps="handled"` and keep the focused field
  visible above the keyboard (`KeyboardAvoidingView` or a keyboard-aware scroll)
- Never lose typed input on blur, back or app backgrounding

## Layout

- Respect safe areas (`useSafeAreaInsets` / `SafeAreaView`) on full-bleed screens
- Check at the smallest supported width (360dp for most Android)
- No nested scroll views in the same direction
- Long lists (over about 20 rows) use `FlatList` / `FlashList` with a stable `keyExtractor`,
  not `ScrollView` + `.map()`

## Motion

- Respect reduced motion: `AccessibilityInfo.isReduceMotionEnabled()` or Reanimated's
  `useReducedMotion()`
- Animate transform and opacity; run animations on the native/UI thread

## Theme and data

- Colours, spacing and fonts from the project theme constants, never raw hex in screens
- Dates, money, phones and addresses through the project's shared formatters, never inline
- Images have explicit dimensions or aspect ratio

## Testing hooks

- If the project uses Maestro or Detox, everything a flow taps has a stable `testID`
