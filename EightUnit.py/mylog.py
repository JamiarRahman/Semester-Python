import logging

logging.basicConfig(filename="mylogfile.log",
                    level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

logging.info("এই তথ্যটি ফাইলে সংরক্ষিত হবে")
logging.error("একটি ত্রুটি ঘটেছে")
