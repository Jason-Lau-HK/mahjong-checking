from ..hand import Hand
from .ruleset import Ruleset
from ..yaku import yaku_jp
from ..tiles import ORPHANS, DRAGONS

from typing import TYPE_CHECKING, Literal
if TYPE_CHECKING:
    from ..yaku.yaku import YakuType

class Ruleset_JP(Ruleset):

    def __init__(self, 
        yakulist: list["YakuType"] = [

            # 二倍役満
            yaku_jp.SuuankouTanki,          # 四暗刻単騎
            yaku_jp.Kokushimusou13Machi,    # 国士無双十三面待ち
            yaku_jp.ChuurenpoutouJunsei,    # 純正九蓮宝燈
            yaku_jp.Daisuushi,              # 大四喜

            # 役満
            yaku_jp.Daisangen,              # 大三元
            yaku_jp.Suuankou,               # 四暗刻
            yaku_jp.Tsuuiisou,              # 字一色
            yaku_jp.Ryuuiisou,              # 緑一色
            yaku_jp.Chinroutou,             # 清老頭
            yaku_jp.Kokushimusou,           # 国士無双
            yaku_jp.Shousuushi,             # 小四喜
            yaku_jp.Suukantsu,              # 四槓子
            yaku_jp.Chuurenpoutou,          # 九蓮宝燈

            # 六飜
            yaku_jp.Chiniisou,              # 清一色

            # 三飜
            yaku_jp.Ryanpeikou,             # 二盃口
            yaku_jp.JunchanTaiyaochuu,      # 純全帯么九
            yaku_jp.Honiisou,               # 混一色

            # 二飜
                                            # ダブル立直、しばらくは不採用
            yaku_jp.SanshokuDoukou,         # 三色同刻
            yaku_jp.Sankantsu,              # 三槓子
            yaku_jp.Toitoihou,              # 対々和
            yaku_jp.Sanankou,               # 三暗刻
            yaku_jp.Shousangen,             # 小三元
            yaku_jp.Honroutou,              # 混老頭
            yaku_jp.Chiitoitsu,             # 七対子
            yaku_jp.HonchanTaiyaochuu,      # 混全帯么九
            yaku_jp.Ikkitsuukan,            # 一気通貫
            yaku_jp.SanshokuDoujun,         # 三色同順

            # 一飜
                                            # 立直、しばらくは不採用
            yaku_jp.Tanyaochuu,             # 断么九
            yaku_jp.MenzenchinTsumohou,     # 門前清自摸和
            yaku_jp.YakuhaiJikaze,          # 役牌（自風）
            yaku_jp.YakuhaiBakaze,          # 役牌（場風）
            yaku_jp.Chun,                   # 中
            yaku_jp.Hatsu,                  # 發
            yaku_jp.Haku,                   # 白
            yaku_jp.Pinfu,                  # 平和
            yaku_jp.Iipeikou,               # 一盃口
                                            # 搶槓、しばらくは不採用
                                            # 嶺上開花、しばらくは不採用
                                            # 海底撈月、しばらくは不採用
                                            # 河底撈魚、しばらくは不採用
                                            # 一発、しばらくは不採用
                                            # ドラ、赤ドラ、北ドラ、しばらくは不採用
                                            # 厳密には役ではない故、ここでチェックすべきではない

        ], 
        incompatibility: dict["YakuType", set["YakuType"]] = {
            yaku_jp.SuuankouTanki: { yaku_jp.Suuankou },
            yaku_jp.Kokushimusou13Machi: { yaku_jp.Kokushimusou },
            yaku_jp.ChuurenpoutouJunsei: { yaku_jp.Chuurenpoutou },
            yaku_jp.Daisuushi: { yaku_jp.Shousuushi },

            yaku_jp.Chiniisou: { yaku_jp.Honiisou },
            yaku_jp.Ryanpeikou: { yaku_jp.Iipeikou },
            yaku_jp.JunchanTaiyaochuu: { yaku_jp.HonchanTaiyaochuu },
        }, 
        *, kuisagari: bool = True, yakuman: bool = True) -> None:
        super().__init__(yakulist, incompatibility, kuisagari=kuisagari, yakuman=yakuman)

        self._min_faan: int = 1
        self._max_faan: int = 1000
        self._pinfu: YakuType = yaku_jp.Pinfu
    
    def get_min_faan(self) -> int:
        return self._min_faan
    
    def get_max_faan(self) -> int:
        return self._max_faan
    
    def set_min_faan(self, i: int) -> None:
        self._min_faan = i

    def set_max_faan(self, i: int) -> None:
        self._max_faan = i

    def set_faan_limits(self, i: int, j: int) -> None:
        self._min_faan = i
        self._max_faan = j
    
    def calculate_fu(self, converted_hand: Hand, prevailing_wind: int, seat_wind: int, agari: Literal["tsumo"] | Literal["ron"]) -> None:
        # Calculate fu based on MahjongSoul
        converted_hand.set_fu(20)
        if converted_hand.get_remaining_tiles():
            counter: dict[int, int] = {}
            for tile in converted_hand.get_all_tiles():
                counter[tile] = counter.get(tile, 0) + 1
            if len(counter) == 7 and all(count == 2 for count in counter.values()):
                converted_hand.set_fu(25)
                return
        
        fu: int = 20    # 底符

        for meld in converted_hand.get_all_melds():
            if meld.is_chow(): continue
            tile = meld.get_tiles()[0]
            add = 2
            if tile in ORPHANS:      add *= 2
            if not meld.is_open():   add *= 2
            if meld.is_kong():       add *= 4
            fu += add
        
        eye = converted_hand.get_eye()
        if eye in DRAGONS:
            fu += 2
        if eye == prevailing_wind:
            fu += 2
        if eye == seat_wind:
            fu += 2

        if agari == "tsumo" and self._pinfu not in converted_hand.get_yakus():
            fu += 2     # 無平和自摸 +2
        elif agari == "ron" and not converted_hand.get_open_melds():
            fu += 10    # 門前榮和 +10

        fu = (fu + 9) // 10 * 10

        converted_hand.set_fu(fu)
    
    def check_possible_yakus(self, hand: Hand, prevailing_wind: int = 0, seat_wind: int = 0, agari: Literal["tsumo"] | Literal["ron"] = "ron") -> tuple[int, list[tuple[Hand, list["YakuType"]]]] | None:
        faan_records: dict[int, list[tuple[Hand, list["YakuType"]]]] = {}

        # We find the eyes first, all yaku hands have eyes
        hand_tiles: list[int] = hand.get_all_tiles()
        repeated_tiles: set[int] = { tile for tile in hand_tiles if hand_tiles.count(tile) > 1 }

        # We brute-force the remaining
        for eye in repeated_tiles:
            for _ in range(2): hand_tiles.remove(eye)
            temp_hand = Hand()
            temp_hand.set_hand(hand.get_open_melds(), hand_tiles.copy(), 
                                agari_kata=hand.get_agari_kata(), agari_tile=hand.get_agari_tile())
            result = self.convert_melds(temp_hand, eye)
            for _ in range(2): hand_tiles.append(eye)
            for converted_hand in result:
                curr_yakuman: int = 0 if self.yakuman else -1
                curr_faan: int = 0
                eaten_yakus: list["YakuType"] = []
                incompatibles: set["YakuType"] = set()
                for yaku in self.yakulist:
                    if yaku in incompatibles: continue
                    if yaku.is_met(converted_hand, self, prevailing_wind, seat_wind, yakuman=curr_yakuman):
                        curr_yakuman += yaku.yakuman
                            
                        if self.kuisagari and hand.get_open_melds():
                            curr_faan += yaku.faan_kuisagari
                        else:
                            curr_faan += yaku.faan
                        eaten_yakus.append(yaku)
                        if yaku in self.incompatibility:
                            incompatibles = incompatibles.union(self.incompatibility[yaku])
                self.calculate_fu(converted_hand, prevailing_wind=prevailing_wind, seat_wind=seat_wind, agari=agari)
                if curr_faan in faan_records:
                    faan_records[curr_faan].append( (converted_hand, eaten_yakus.copy()) )
                else:
                    faan_records[curr_faan] = [ (converted_hand, eaten_yakus.copy()) ]

        if not faan_records:
            return None
        return max(faan_records.items())
