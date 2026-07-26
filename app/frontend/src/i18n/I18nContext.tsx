import { createContext, useCallback, useContext, useEffect, useState } from "react";
import enUS from "./locales/en-US.json";
import enGB from "./locales/en-GB.json";
import zhCN from "./locales/zh-CN.json";
import zhHant from "./locales/zh-Hant.json";
import frFR from "./locales/fr-FR.json";
import deDE from "./locales/de-DE.json";
import jaJP from "./locales/ja-JP.json";
import koKR from "./locales/ko-KR.json";
import hiIN from "./locales/hi-IN.json";
import ar from "./locales/ar.json";

type Locale = string;
const STORAGE_KEY = "locale";

const translations: Record<string, Record<string, string>> = {
  "en-US": enUS,
  "en-GB": enGB,
  "zh-CN": zhCN,
  "zh-Hant": zhHant,
  "fr-FR": frFR,
  "de-DE": deDE,
  "ja-JP": jaJP,
  "ko-KR": koKR,
  "hi-IN": hiIN,
  "ar": ar,
};

export type LocaleMeta = {
  code: string;
  name: string;
  dir: "ltr" | "rtl";
  /** true = values were produced by a generative model (show the AI-translation notice) */
  machineTranslated: boolean;
};

const I18nContext = createContext<{
  locale: Locale;
  setLocale: (l: Locale) => void;
  t: (key: string) => string;
  locales: LocaleMeta[];
}>({
  locale: "en-US",
  setLocale: () => {},
  t: (k) => k,
  locales: [],
});

// Authoritative (human-authored): the English variants + Simplified Chinese.
// Everything else — incl. Traditional Chinese (converted) — is machine-translated
// and gets the in-app AI-translation notice.
export const availableLocales: LocaleMeta[] = [
  { code: "en-US", name: "English (US)", dir: "ltr", machineTranslated: false },
  { code: "en-GB", name: "English (UK)", dir: "ltr", machineTranslated: false },
  { code: "zh-CN", name: "简体中文", dir: "ltr", machineTranslated: false },
  { code: "zh-Hant", name: "繁體中文", dir: "ltr", machineTranslated: true },
  { code: "fr-FR", name: "Français", dir: "ltr", machineTranslated: true },
  { code: "de-DE", name: "Deutsch", dir: "ltr", machineTranslated: true },
  { code: "ja-JP", name: "日本語", dir: "ltr", machineTranslated: true },
  { code: "ko-KR", name: "한국어", dir: "ltr", machineTranslated: true },
  { code: "hi-IN", name: "हिन्दी", dir: "ltr", machineTranslated: true },
  { code: "ar", name: "العربية", dir: "rtl", machineTranslated: true },
];

export function I18nProvider({ children }: { children: React.ReactNode }) {
  const [locale, setLocaleState] = useState<Locale>(() => {
    const saved = localStorage.getItem(STORAGE_KEY);
    return saved && translations[saved] ? saved : "en-US";
  });

  useEffect(() => {
    localStorage.setItem(STORAGE_KEY, locale);
    const meta = availableLocales.find((l) => l.code === locale);
    const root = document.documentElement;
    root.setAttribute("dir", meta?.dir ?? "ltr");
    root.setAttribute("lang", locale);
  }, [locale]);

  const setLocale = useCallback((l: Locale) => setLocaleState(l), []);

  const t = useCallback(
    (key: string) => {
      const table = translations[locale] ?? translations["en-US"];
      // fall back to English (not the raw key) if a translation is missing
      return table[key] ?? translations["en-US"][key] ?? key;
    },
    [locale]
  );

  return (
    <I18nContext.Provider value={{ locale, setLocale, t, locales: availableLocales }}>
      {children}
    </I18nContext.Provider>
  );
}

export function useI18n() {
  return useContext(I18nContext);
}
