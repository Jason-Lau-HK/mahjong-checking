from .ruleset import Ruleset
from ..yaku import yaku_hk

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..yaku.yaku import YakuType

class Ruleset_HK(Ruleset):
    def __init__(self, 
        yakulist: list["YakuType"] = [
        # 十三飜
        yaku_hk.AllKongs,               # 四槓子．十八羅漢
        yaku_hk.ThirteenOrphans,        # 十三么．國士無雙
        yaku_hk.BigFourWinds,           # 大四喜
                                        # 天．地．人糊　暫不納入

        # 十飜
        yaku_hk.NineGates,              # 九蓮寶燈．九子連環
        yaku_hk.AllTerminals,           # 清么九．清老頭
        yaku_hk.AllHonors,              # 字一色

        # 八飜
        yaku_hk.FourConcealedPungs,     # 坎坎糊．四暗刻
                                        # 大花胡．八仙過海　暫不納入
                                        # 槓上槓自摸　不納入
        yaku_hk.BigThreeDragons,        # 大三元

        # 七飜
        yaku_hk.FullFlush,              # 清一色

        # 六飜
        yaku_hk.LittleFourWinds,        # 小四喜

        # 五飜
        yaku_hk.LittleThreeDragons,     # 小三元

        # 四飜
        yaku_hk.AllTerminalsHonors,     # 花么九．混老頭

        # 三飜
        yaku_hk.HalfFlush,              # 混一色
        yaku_hk.AllPungs,               # 對對糊
                                        # 花糊　暫不納入

        # 兩飜
                                        # 一臺花．梅蘭菊竹．春夏秋冬　暫不納入

        # 一飜
                                        # 槓上開花　不納入
                                        # 海底撈月　不納入
                                        # 搶槓　不納入
        yaku_hk.PrevailingWind,         # 圈風
        yaku_hk.SeatWind,               # 門風
        yaku_hk.RedDragon,              # 紅中
        yaku_hk.GreenDragon,            # 發財
        yaku_hk.WhiteDragon,            # 白板
        yaku_hk.ConcealedHand,          # 門前清
        yaku_hk.Tsumo,                  # 自摸
                                        # 無花．正花　不納入
        yaku_hk.AllChows                # 平糊
    ], 
    incompatibility: dict["YakuType", set["YakuType"]] = {
        yaku_hk.AllKongs: { yaku_hk.AllPungs },
        yaku_hk.BigFourWinds: { yaku_hk.LittleFourWinds, yaku_hk.AllPungs, yaku_hk.PrevailingWind, yaku_hk.SeatWind },
        yaku_hk.NineGates: { yaku_hk.FullFlush, yaku_hk.HalfFlush, yaku_hk.ConcealedHand },
        yaku_hk.AllTerminals: { yaku_hk.AllTerminalsHonors, yaku_hk.AllPungs },
        yaku_hk.AllHonors: { yaku_hk.AllPungs },
        yaku_hk.FourConcealedPungs: { yaku_hk.AllPungs, yaku_hk.ConcealedHand },
        yaku_hk.BigThreeDragons: { yaku_hk.LittleThreeDragons, yaku_hk.RedDragon, yaku_hk.GreenDragon, yaku_hk.WhiteDragon },
        yaku_hk.FullFlush: { yaku_hk.HalfFlush },
        yaku_hk.LittleFourWinds: { yaku_hk.PrevailingWind, yaku_hk.SeatWind },
        yaku_hk.LittleThreeDragons: { yaku_hk.RedDragon, yaku_hk.GreenDragon, yaku_hk.WhiteDragon },
        yaku_hk.AllTerminalsHonors: { yaku_hk.AllPungs },
    }, 
    *, kuisagari: bool = False, yakuman: bool = False) -> None:
        super().__init__(yakulist, incompatibility, kuisagari=kuisagari, yakuman=yakuman)

        self._min_faan: int = 3
        self._max_faan: int = 13
    
    