ONE_P = 11
TWO_P = 12
THREE_P = 13
FOUR_P = 14
FIVE_P = 15
SIX_P = 16
SEVEN_P = 17
EIGHT_P = 18
NINE_P = 19

ONE_S = 21
TWO_S = 22
THREE_S = 23
FOUR_S = 24
FIVE_S = 25
SIX_S = 26
SEVEN_S = 27
EIGHT_S = 28
NINE_S = 29

ONE_M = 31
TWO_M = 32
THREE_M = 33
FOUR_M = 34
FIVE_M = 35
SIX_M = 36
SEVEN_M = 37
EIGHT_M = 38
NINE_M = 39

EAST = 41
SOUTH = 49
WEST = 51
NORTH = 59

RED = 61
GREEN = 69
WHITE = 71

PINZU = { ONE_P, TWO_P, THREE_P, FOUR_P, FIVE_P, SIX_P, SEVEN_P, EIGHT_P, NINE_P }  # { x | x ϵ [11, 19] }
SOHZU = { ONE_S, TWO_S, THREE_S, FOUR_S, FIVE_S, SIX_S, SEVEN_S, EIGHT_S, NINE_S }  # { x | x ϵ [21, 29] }
MANZU = { ONE_M, TWO_M, THREE_M, FOUR_M, FIVE_M, SIX_M, SEVEN_M, EIGHT_M, NINE_M }  # { x | x ϵ [31, 39] }

WINDS = { EAST, SOUTH, WEST, NORTH }        # { x | x ϵ [41, 59] ∧ x ≡ ±1 (mod 10) }
DRAGONS = { RED, GREEN, WHITE }             # { x | x ϵ [61, 71] ∧ x ≡ ±1 (mod 10) }
HONORS = WINDS | DRAGONS                    # { x | x ϵ [41, 71] ∧ x ≡ ±1 (mod 10) }

TERMINALS = { ONE_P, NINE_P, ONE_S, NINE_S, ONE_M, NINE_M }     # { x | x ϵ [11, 39] ∧ x ≡ ±1 (mod 10) }
ORPHANS = TERMINALS | HONORS      # { x | x ϵ [11, 71] ∧ x ≡ ±1 (mod 10) }

ALL_TILES = PINZU | SOHZU | MANZU | HONORS

TILE_NAMES = {
    ONE_P: "一筒", TWO_P: "二筒", THREE_P: "三筒", FOUR_P: "四筒", FIVE_P: "五筒",
    SIX_P: "六筒", SEVEN_P: "七筒", EIGHT_P: "八筒", NINE_P: "九筒",
    ONE_S: "一索", TWO_S: "二索", THREE_S: "三索", FOUR_S: "四索", FIVE_S: "五索",
    SIX_S: "六索", SEVEN_S: "七索", EIGHT_S: "八索", NINE_S: "九索",
    ONE_M: "一萬", TWO_M: "二萬", THREE_M: "三萬", FOUR_M: "四萬", FIVE_M: "五萬",
    SIX_M: "六萬", SEVEN_M: "七萬", EIGHT_M: "八萬", NINE_M: "九萬",
    EAST: "東", SOUTH: "南", WEST: "西", NORTH: "北",
    RED: "中", GREEN: "發", WHITE: "白"
}

def name(i: int) -> str:
    return TILE_NAMES.get(i, "錯誤")

def label_mapping(num: int, reverse: bool = False) -> int:
    """
    Map one-hot [0, 34) encoding to corresponding tile number.

    reverse `bool`
    - True: one-hot encoding to tile number
    - False: tile number to one-hot encoding 
    
    :param nums: A numpy array of numbers as inputs
    :type nums: NDArray[np.uint8]
    :param reverse: 
    - True for one-hot to tile numbers
    - False for tile numbers to one-hot
    :type reverse: bool
    :return: A numpy array of numbers as outputs
    :rtype: NDArray[np.uint8]
    """
    if reverse:
        return list(TILE_NAMES.keys()).index(int(num))
    else:
        return list(TILE_NAMES.keys())[int(num)]