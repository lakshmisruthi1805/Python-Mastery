queue_input = input()
guest_of_honour = input().strip()
person_leaving_queue = input().strip()
queue = [name.strip() for name in queue_input.split(",")]
queue.insert(0, guest_of_honour)
queue.remove(person_leaving_queue)
served_person = queue.pop(0)
print(f"Served: {served_person}")
print(f"Queue: {queue}")
