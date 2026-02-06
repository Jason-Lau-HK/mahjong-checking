from src import MahjongChecker, mahjong

def main():
    print("Mahjong Yaku Checker")
    print()

    checker = MahjongChecker(mahjong.Ruleset_HK(), model="model_02")
    image_path = "images/hands/hand_14.png"

    # hand = checker.check(image_path, num_tiles=18)
    # print(hand.overview())
    hand = checker.check("images/hands/hand_9.png", num_tiles=18)
    print()
    hand = checker.check("images/hands/hand_10.png", num_tiles=18)
    print()
    hand = checker.check("images/hands/hand_11.png", num_tiles=18)
    print()
    hand = checker.check("images/hands/hand_12.png", num_tiles=13)
    print()
    hand = checker.check("images/hands/hand_13.png", num_tiles=17)
    print()
    hand = checker.check("images/hands/hand_14.png", num_tiles=18)
    print()
    hand = checker.check("images/hands/hand_15.png", num_tiles=18)
    print()
    hand = checker.check("images/hands/hand_16.png", num_tiles=18)
    print()


if __name__ == "__main__":
    main()
