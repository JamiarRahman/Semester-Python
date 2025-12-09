class FactorialIterator:
    def __init__(self, n):
        self.n = n              # যত পর্যন্ত গুন করতে হবে
        self.current = 1        # শুরু ১ থেকে
        self.result = 1         # ফলাফল রাখবে

    def __iter__(self):
        return self             # self কে iterator হিসেবে ফেরত দেয়

    def __next__(self):
        if self.current > self.n:
            raise StopIteration     # শেষ হলে লুপ বন্ধ
        self.result *= self.current # গুন করছে
        self.current += 1           # পরের সংখ্যায় যাবে
        return self.result          # বর্তমান ফলাফল দিবে
