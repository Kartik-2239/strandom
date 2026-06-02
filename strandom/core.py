# Mersenne Twister
class StRandom:
    def __init__(self):
        self.nums = [0] * 624
        self.index = 0
        self.seed_value = 0
        self.initialGen()
        self.twist()
        self.state = 0

    def random(self):
        # if self.seed is None:
        #     self.seed = 90
        #     self.nums[0] = self.seed
        if self.index == 624:
            self.index = 0
            self.state += 1
            self.initialGen()
            self.twist()
            return self.extract_number(self.index)
            
        else:
            return self.extract_number(self.index)
    
    def random_int(self, a, b=None):
        if b is None:
            b = a
            a = 0
        return a + int(self.random() * (b - a + 1))

    def random_range(self, length):
        return [self.random() for _ in range(length)]

    def initialGen(self):
        for i in range(1,624):
            self.nums[i] = (1812433253*(self.nums[i-1] ^ self.nums[i-1] >> 30) + i) % 2**32

    def twist(self):
        l = []
        for i in range(624):
            y = (self.nums[i] & 0x80000000) | (self.nums[(i + 1) % 624] & 0x7fffffff)
            self.nums[i] = self.nums[(i + 397) % 624] ^ (y >> 1)
            if y % 2 != 0:
                l.append(self.nums[i] ^ 0x9908b0df)
            else:
                l.append(self.nums[i])
        
        for i in range(len(l)):
            y = l[i]

            y = y ^ (y>>11)

            y = y ^ ((y<<7) & 0x9d2c5680)

            y = y ^ ((y<<15) & 0xefc60000)

            y = y ^ (y>>18)
            l[i] = y
        self.nums = l

    def extract_number(self, index):
        a = self.nums[index] >> 5
        b = self.nums[(index + 1) % 624] >> 6
        self.index += 1
        x = (a << 26) + b
        return x / 2**53

    def seed(self, seed: int):
        self.seed_value = seed
        self.nums[0] = seed
        self.index = 0
        self.initialGen()
        self.twist()
        self.state = 0

# def getStockPrice():
#     return 100 + strandom.random() * 20

strandom = StRandom()

    
# if __name__ == "__main__":
#     s = 13
#     st_random = StRandom(s)
#     print(st_random.generate())