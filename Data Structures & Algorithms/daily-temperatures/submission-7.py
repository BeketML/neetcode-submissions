class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        answer = [0] * n          # answer[d] = дней до более тёплого дня
        waiting_days = []         # индексы дней, для которых тёплый день ещё не найден

        for today in range(n):
            today_temp = temperatures[today]

            # Пока есть ожидающие дни, которые холоднее сегодняшнего,
            # сегодняшний день - их более тёплый день.
            while waiting_days and temperatures[waiting_days[-1]] < today_temp:
                cold_day = waiting_days.pop()
                answer[cold_day] = today - cold_day

            waiting_days.append(today)

        return answer