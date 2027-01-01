# Asset licenses: icons and fonts

Licenses of common icon sets and fonts, for the license step of `lockdown`. A license being "not permissive" isn't automatically a problem: it's a problem when the project doesn't do what the license asks (attribution, share-alike) or uses the asset in a way it forbids. When in doubt, check the upstream project's own license file: package summaries are sometimes wrong.

## react-icons

Every react-icons set keeps its original project's license. Check the set on every `import … from 'react-icons/<set>'`. react-icons' own manifest lists BoxIcons as MIT, but the icons are CC BY 4.0.

| | Sets |
|---|---|
| Permissive (MIT or Apache-2.0), safe to use | `ai` `bs` `cg` `di` `fc` `fi` `go` `gr` `hi` `hi2` `io` `io5` `lia` `md` `pi` `rx` `sl` `tb` |
| Needs attention | `bi` CC BY 4.0 · `ci` MPL-2.0 · `fa` `fa6` CC BY 4.0 · `gi` CC BY 3.0 · `im` CC BY 4.0 · `lu` ISC · `ri` Remix Icon License · `si` CC0 (brand logos, trademarks apply) · `ti` CC BY-SA 3.0 · `tfi` OFL · `vsc` CC BY 4.0 · `wi` OFL |

- A set in neither list (a newer react-icons version): check its upstream license before treating it as safe.
- Replacing a set: Tabler (`tb`) and Heroicons 2 (`hi2`) cover most needs.
- `import type { IconType } from 'react-icons'` (the root package, MIT) is fine.

```ts
// needs attention: CC BY 4.0 via Font Awesome
import { FaFire } from 'react-icons/fa'
// safe: MIT
import { TbFlame } from 'react-icons/tb'
```

ISC (`lu`, Lucide) is permissive and close to MIT. It's listed under "needs attention" only because it requires keeping the license notice; most bundlers and projects already do.

## Other icon libraries

| Library | License | Note |
|---|---|---|
| Material Icons / Material Symbols | Apache-2.0 | |
| Heroicons, Tabler, Feather, Phosphor, Radix Icons | MIT | |
| Lucide | ISC | keep the notice |
| Font Awesome Free | icons CC BY 4.0, fonts OFL, code MIT | attribution for the icons |
| Simple Icons | CC0 | brand logos stay trademarks: follow each brand's guidelines |
| Font Awesome Pro, Streamline, Flaticon, Noun Project | commercial or attribution | check the plan and terms |

## Fonts

- Google Fonts are almost all OFL or Apache-2.0: free to use, embed and self-host. OFL forbids selling the font on its own and using its reserved name for a modified version.
- System fonts (San Francisco, Segoe UI) can be used through `system-ui`, but their files can't be bundled or self-hosted.
- Commercial fonts: self-hosting or web use usually needs a web license. Check before bundling a font file found in a design file.

## Images and illustrations

- Unsplash and Pexels: free with their own licenses (no attribution required, no selling unaltered copies, no implied endorsement).
- Photos of people need a model release for commercial use; logos and brand images are trademarks.
- Images taken from a search engine or social media have no license by default.
