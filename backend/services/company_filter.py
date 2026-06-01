from config import (
    MIN_TARGET_SIZE,
    MAX_TARGET_SIZE
)

def company_size_valid(job):

    count = job.get("companyEmployeeCount")

    if count is None:
        return False
        
    return (
        MIN_TARGET_SIZE
        <= count
        <= MAX_TARGET_SIZE
    )