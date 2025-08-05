#AI job sheduler project
import heapq

job_queue=[]
heapq.heappush(job_queue,(3, "Chrome"))
heapq.heappush(job_queue,(4, "Spotify"))
heapq.heappush(job_queue,(1, "Google"))
heapq.heappush(job_queue,(2, "VS code"))

print("\n---Executing the rpiority job---")

while job_queue:
    priority,task=heapq.heappop(job_queue)

    print(f"{task} executed(priority {priority})")