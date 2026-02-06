"""Japanese 4-people Mahjong Yaku (winning hand patterns) checking module."""

from .chiitoitsu import Chiitoitsu
from .chiniisou import Chiniisou
from .chinroutou import Chinroutou
from .chun import Chun
from .chuurenpoutou_junsei import ChuurenpoutouJunsei
from .chuurenpoutou import Chuurenpoutou
from .daisangen import Daisangen
from .daisuushi import Daisuushi
from .haku import Haku
from .hatsu import Hatsu
from .honchan_taiyaochuu import HonchanTaiyaochuu
from .honiisou import Honiisou
from .honroutou import Honroutou
from .iipeikou import Iipeikou
from .ikkitsuukan import Ikkitsuukan
from .junchan_taiyaochuu import JunchanTaiyaochuu
from .kokushimusou_13machi import Kokushimusou13Machi
from .kokushimusou import Kokushimusou
from .menzenchin_tsumohou import MenzenchinTsumohou
from .pinfu import Pinfu
from .ryanpeikou import Ryanpeikou
from .ryuuiisou import Ryuuiisou
from .sanankou import Sanankou
from .sankantsu import Sankantsu
from .sanshoku_doujun import SanshokuDoujun
from .sanshoku_doukou import SanshokuDoukou
from .shousangen import Shousangen
from .shousuushi import Shousuushi
from .suuankou_tanki import SuuankouTanki
from .suuankou import Suuankou
from .suukantsu import Suukantsu
from .tanyaochuu import Tanyaochuu
from .toitoihou import Toitoihou
from .tsuuiisou import Tsuuiisou
from .yakuhai_bakaze import YakuhaiBakaze
from .yakuhai_jikaze import YakuhaiJikaze

Suttan = SuuankouTanki
Kokushi13 = Kokushimusou13Machi
JunseiChuuren = ChuurenpoutouJunsei
JunseiChuurenpoutou = ChuurenpoutouJunsei
Taasuushi = Daisuushi

Suuan = Suuankou
Chinrou = Chinroutou
Kokushi = Kokushimusou
Shiisanyaochuu = Kokushimusou
Chuuren = Chuurenpoutou

Chinitsu = Chiniisou

Ryanpei = Ryanpeikou
Junchan = JunchanTaiyaochuu
Honitsu = Honiisou

Sandoukou = SanshokuDoukou
Toitoi = Toitoihou
Sanan = Sanankou
Shousan = Shousangen
Honrou = Honroutou
Chiitoi = Chiitoitsu
Chanta = HonchanTaiyaochuu
Ittsuu = Ikkitsuukan
Sanshoku = SanshokuDoujun

Tanyao = Tanyaochuu
MenzenTsumo = MenzenchinTsumohou
Tsumo = MenzenchinTsumohou
FanpaiJikaze = YakuhaiJikaze
FanpaiBakaze = YakuhaiBakaze


__all__ = [
    "SuuankouTanki",
    "Kokushimusou13Machi",
    "ChuurenpoutouJunsei",
    "Daisuushi",

    "Daisangen",
    "Suuankou",
    "Tsuuiisou",
    "Ryuuiisou",
    "Chinroutou",
    "Kokushimusou",
    "Shousuushi",
    "Suukantsu",
    "Chuurenpoutou",

    "Chiniisou",

    "Ryanpeikou",
    "JunchanTaiyaochuu",
    "Honiisou",

    "SanshokuDoukou",
    "Sankantsu",
    "Toitoihou",
    "Sanankou",
    "Shousangen",
    "Honroutou",
    "Chiitoitsu",
    "HonchanTaiyaochuu",
    "Ikkitsuukan",
    "SanshokuDoujun",

    "Tanyaochuu",
    "MenzenchinTsumohou",
    "YakuhaiJikaze",
    "YakuhaiBakaze",
    "Chun",
    "Hatsu",
    "Haku",
    "Pinfu",
    "Iipeikou",

    "Suuan",
    "Chinrou",
    "Kokushi",
    "Shiisanyaochuu",
    "Chuuren",
    "Chinitsu",
    "Ryanpei",
    "Junchan",
    "Honitsu",
    "Sandoukou",
    "Toitoi",
    "Sanan",
    "Shousan",
    "Honrou",
    "Chiitoi",
    "Chanta",
    "Ittsuu",
    "Sanshoku",
    "Tanyao",
    "MenzenTsumo",
    "Tsumo",
    "FanpaiJikaze",
    "FanpaiBakaze",
]