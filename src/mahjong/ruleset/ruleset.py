from ..hand import Hand
from ..meld import Meld

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from ..yaku.yaku import YakuType

class Ruleset:

    @staticmethod
    def convert_melds(hand: Hand, eye: int) -> list[Hand]:
        combinations: list[Hand] = []
        
        def _recurse_convert(meld_list: list[Meld], remaining_count: dict[int, int], unchecked_tiles: list[int]) -> None:

            if len(unchecked_tiles) == 0:
                new_hand = Hand()
                new_hand.set_converted_hand(eye, hand.get_open_melds().copy(), meld_list.copy(), [tile for tile, count in remaining_count.items() for _ in range(count)], 
                                        agari_kata=hand.get_agari_kata(), agari_tile=hand.get_agari_tile())
                if not any(h == new_hand for h in combinations):
                    combinations.append(new_hand)
            
            cache: list[int] = []
            meld_found: bool = False
            for tile in unchecked_tiles.copy():
                # We anchor each tile, and use it to check if a meld can be made
                if tile in cache:
                    continue
                cache.append(tile)

                if remaining_count[tile] >= 4:
                    meld_found = True
                    kong = Meld([tile]*4)

                    meld_list.append(kong)
                    remaining_count[tile] -= 4
                    for _ in range(4): unchecked_tiles.remove(tile)

                    _recurse_convert(meld_list, remaining_count, unchecked_tiles)

                    for _ in range(4): unchecked_tiles.append(tile)
                    remaining_count[tile] += 4
                    meld_list.pop()
                
                if remaining_count[tile] >= 3:
                    meld_found = True
                    pung = Meld([tile]*3)

                    meld_list.append(pung)
                    remaining_count[tile] -= 3
                    for _ in range(3): unchecked_tiles.remove(tile)

                    _recurse_convert(meld_list, remaining_count, unchecked_tiles)

                    for _ in range(3): unchecked_tiles.append(tile)
                    remaining_count[tile] += 3
                    meld_list.pop()
                
                if remaining_count.get(tile+1, 0) > 0 and remaining_count.get(tile+2, 0) > 0:
                    meld_found = True
                    chow = Meld([tile, tile+1, tile+2])

                    meld_list.append(chow)
                    remaining_count[tile] -= 1
                    remaining_count[tile+1] -= 1
                    remaining_count[tile+2] -= 1

                    unchecked_tiles.remove(tile)
                    unchecked_tiles.remove(tile+1)
                    unchecked_tiles.remove(tile+2)

                    _recurse_convert(meld_list, remaining_count, unchecked_tiles)

                    unchecked_tiles.append(tile)
                    unchecked_tiles.append(tile+1)
                    unchecked_tiles.append(tile+2)
                    
                    remaining_count[tile] += 1
                    remaining_count[tile+1] += 1
                    remaining_count[tile+2] += 1
                    meld_list.pop()   

            if not meld_found:
                new_hand = Hand()
                new_hand.set_converted_hand(eye, hand.get_open_melds().copy(), meld_list.copy(), [tile for tile, count in remaining_count.items() for _ in range(count)], 
                                        agari_kata=hand.get_agari_kata(), agari_tile=hand.get_agari_tile())
                if not any(h == new_hand for h in combinations):
                    combinations.append(new_hand)
            
        tiles = hand.get_all_tiles()
        _recurse_convert([], { k: tiles.count(k) for k in set(tiles) }, tiles.copy())
        return combinations

    def __init__(self, yakulist: list["YakuType"] = [], incompatibility: dict["YakuType", set["YakuType"]] = {}, 
                 *, kuisagari: bool = False, yakuman: bool = False) -> None:
        self.yakulist: list["YakuType"] = yakulist
        self.incompatibility: dict["YakuType", set["YakuType"]] = incompatibility
        self.kuisagari: bool = kuisagari
        self.yakuman: bool = yakuman

    def check_possible_yakus(self, hand: Hand, prevailing_wind: int = 0, seat_wind: int = 0, ) -> tuple[int, list[tuple[Hand, list["YakuType"]]]] | None:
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
                
                if curr_faan in faan_records:
                    faan_records[curr_faan].append( (converted_hand, eaten_yakus.copy()) )
                else:
                    faan_records[curr_faan] = [ (converted_hand, eaten_yakus.copy()) ]

        if not faan_records:
            return None
        return max(faan_records.items())

    def check_yaku(self, hand: Hand, prevailing_wind: int = 0, seat_wind: int = 0) -> Hand:
        results = self.check_possible_yakus(hand, prevailing_wind, seat_wind)
        if results is None:
            return hand
        else:
            faan, list_of_yakus = results
            converted_hand, yakus = list_of_yakus[0]
            converted_hand.set_yakus_faan(yakus, faan)
            return converted_hand
    
    def check_tenpai(self, hand: Hand, prevailing_wind: int = 0, seat_wind: int = 0) -> dict[int, tuple[int, list["YakuType"]]]:
        tenpai_records: dict[int, tuple[int, list["YakuType"]]] = {}
        hand_tiles: list[int] = hand.get_all_tiles()
        all_tiles: set[int] = set(range(1, 10)) | set(range(11, 20)) | set(range(21, 30)) | set(range(31, 38)) | set(range(41, 50)) | set(range(51, 60)) | set(range(61, 70))
        for tile in all_tiles:
            temp_hand = Hand()
            temp_hand.set_hand(hand.get_open_melds(), hand_tiles + [tile], 
                               agari_kata=hand.get_agari_kata(), agari_tile=hand.get_agari_tile())
            result = self.check_possible_yakus(temp_hand, prevailing_wind, seat_wind)
            if result is not None:
                faan, list_of_yakus = result
                _, yakus = list_of_yakus[0]
                tenpai_records[tile] = (faan, yakus)
        return tenpai_records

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