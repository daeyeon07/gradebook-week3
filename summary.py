# summary.py
# 전체 성적 요약을 출력하는 모듈


def print_summary(scores, average):
    """과목별 점수와 평균을 한눈에 요약 출력한다."""
    highest = max(scores, key=scores.get)
    lowest  = min(scores, key=scores.get)

    print("\n" + "=" * 30)
    print("       성적 요약")
    print("=" * 30)
    print(f"  수강 과목 수:  {len(scores)}개")
    print(f"  평균 점수:    {average:.1f}점")
    print(f"  최고 과목:    {highest} ({scores[highest]:.1f}점)")
    print(f"  최저 과목:    {lowest} ({scores[lowest]:.1f}점)")
    print("=" * 30)
