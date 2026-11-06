# Font assets

The website serves these fonts locally. No Google Fonts API, font CDN, or
network access is needed to build or browse the site.

| Local asset | Source | Preparation |
| --- | --- | --- |
| `cormorant-garamond-latin.woff2` | [Cormorant Garamond](https://github.com/CatharsisFonts/Cormorant/tree/6d210fd3550b7358ca62d6ba3e354ec1ec940813), `fonts/variable/CormorantGaramond[wght].ttf` | Normal, weight 500; Latin characters used by the site |
| `noto-serif-jp-brand.woff2` | [Noto Serif JP](https://github.com/notofonts/noto-cjk/tree/985fa52c81c1d6692ccdd82bc3656e8fb932fd89), `google-fonts/NotoSerifJP[wght].ttf` | Normal, weight 500; only `牢屋敷` |

Both fonts are distributed under the SIL Open Font License 1.1. Full license
and copyright notices are included in this directory. The Noto license text
was obtained from the [official Google Fonts distribution](https://github.com/google/fonts/blob/main/ofl/notoserifjp/OFL.txt).

The subset files are committed assets. Their CSS family aliases are
`Rouyashiki Display` and `Rouyashiki Mincho`. Body text and secondary Japanese
annotations use system fonts; the Mincho subset is not a general CJK font.

## Optional regeneration

This is an asset-authoring operation, not an installation or build step:

1. Download the two TTF files from the pinned source revisions above into a
   temporary directory as `cormorant.ttf` and `noto-serif-jp.ttf`.
2. In a separate Python environment, install `fonttools` and `brotli`.
3. Run `python scripts/prepare-fonts.py <temporary-directory>`.
4. Review the updated font assets. If the Japanese wordmark changes, update
   the script's character list and the CSS `unicode-range` together.

Hugo fingerprints the font URLs. Changing a font automatically changes its
public URL without leaving browsers on a stale cached copy.

## Original artwork

The window, circle mark, and the sharing composition were
drawn for Rouyashiki. Editable sources are in `assets/images/`,
`static/favicon.svg`, and `artwork/og.html`.
