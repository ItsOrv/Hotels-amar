import random

def random_numbers(eghamat_min, eghamat_max, vorod_min, vorod_max, khoroj_min, khoroj_max, otagh_min, otagh_max):
    """
    تولید مقادیر تصادفی بر اساس مینیمم و ماکزیمم داده شده.
    """
    eghamat_random = random.randint(eghamat_min, eghamat_max)
    vorod_random = random.randint(vorod_min, vorod_max)
    khoroj_random = random.randint(khoroj_min, khoroj_max)
    otagh_random = random.randint(otagh_min, otagh_max)
    print(f"اعداد تصادفی تولید شدند:")    
    return eghamat_random, vorod_random, khoroj_random, otagh_random


def distribute_random_numbers():
    """توزیع تصادفی اعداد در ماه."""
    # TODO: کد مربوطه را اینجا اضافه کنید.
    pass

def auto_detect_numbers():
    """تشخیص خودکار اعداد."""
    # TODO: کد مربوطه را اینجا اضافه کنید.
    pass


def choose_rand():
    """
    انتخاب روش تولید اعداد تصادفی       
    """
