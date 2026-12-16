# Filipino animation projects

Para sa mga Filipino animated story at Reels sa project na ito, gamitin ang $pinoy-v3 bilang default. Sundin ang pinakabagong bilin ng user kung may pagbabago.

- Ipakita muna ang picture timeline, mga tauhan, galaw at camera directions bago mag-render ng bagong episode. Hintayin ang approval maliban kung diretsong video ang hiling. Kung approved na, ituloy ang production.
- Sa bagong checkout, patakbuhin ang `python .agents/skills/pinoy-v3/restore.py` bago suriin ang mga frame. Binubuo at sinusuri nito ang orihinal na reference mula sa mga bahagi sa repo. Kung may error sa verification, itigil muna ang pagdisenyo at iulat ang problema.
- Ang tanging batayan ng itsura, galaw at captions ay ang final na “Nay, Pahinga Muna” (Nay-Pahinga-Muna-V3-Pepe-Reels-Highlight.mp4). Nasa `.agents/skills/pinoy-v3/references/Pepe-Reels.mp4` ang eksaktong kopya. Suriin ang mga frame nito bago magdisenyo. Huwag paghaluin ang ibang style, lumang render o walking test.
- Panatilihin ang bilog na mukha, malinis na dark outlines, simpleng 2D na katawan, manipis na braso at binti, ekspresyon, mainit na kulay at lalim ng paligid. Sundin ang timing ng hakbang, kilos ng kamay, camera tracking, reaction shots at close-up sa reference. Iangkop ang mga tauhan, tagpuan at haba sa bagong kuwento.
- Gamitin ang ibinigay na recording kung mayroon. Para sa narrated episodes, ang napiling ElevenLabs voice ay Pepe - The Novel Narrator. Iayon sa aktuwal na audio ang lip sync, music, sound effects at timing. Hindi nagbibigay ng pahintulot ang file na ito para bumili, gumastos o mag-publish.
- Gamitin ang Reels caption style ng skill. Arial Bold, puti na may dark outline, bottom center, 345 px mula sa ibaba sa 1080 x 1920. Dilaw lang ang kasalukuyang binibigkas na salita.
- Sa bagong checkout, patakbuhin ang `python Sulat/anikuwento_assets.py` para maibalik ang “Panaginip” at masuri ang mga font. Gamitin ang kanta mula sa intro hanggang matapos ang video, ayon sa V3 mix sa `Sulat/sound3.py`. Panatilihing malinaw ang boses ni Pepe. Iayon ang lakas sa emosyon ng kuwento at hinaan nang unti-unti sa huling dalawang segundo.
- Gamitin ang Arial Bold kung available. Kung wala ito sa Cloud, gamitin ang kasamang Liberation Sans Bold sa pamamagitan ng `caption_filter`. I-check ang lapad at hati ng captions. Para sa iba pang teksto, gamitin ang `font_path`.
- I-export ang MP4 sa 1080 x 1920, 30 fps. I-check ang video at audio bago ibigay.
