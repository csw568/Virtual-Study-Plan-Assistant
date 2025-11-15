# Write your code here >>>
from huggingface_hub import InferenceClient

def main():
    subjects_dict = {}
    total_study_time = 0
    while True:
        subject_name = input("Enter subject name: ")
        if subject_name == "":
            break

        while True:
            time_str = input(f"Enter time allocated for {subject_name}: ")
            if time_str == "":
                # If the user leaves time blank, do NOT add subject
                time_allocated = None
                break
            try:
                time_allocated = int(time_str)
                if time_allocated > 0:
                    # Only add subject if a valid value is found
                    subjects_dict[subject_name] = time_allocated
                    total_study_time += time_allocated
                    break
                else:
                    continue  # Not positive, ask again
            except ValueError:
                # print("Please enter an integer number for the time.")
                continue  # Prompt again

    # Only print when there is at least 1 subject
    if subjects_dict:
        print(f"subjects = {subjects_dict}")

        total_break_time = (total_study_time // 45) * 15
        total_time = total_study_time + total_break_time
        print("Your study plan:")
        # for ... in subjects_dict: just returns keys, not key+value pairs.
        for key, value in subjects_dict.items():
            print(f"{key}: {value} minutes")
        print(f"Total study time: {total_study_time} minutes")
        print(f"Total time including breaks: {total_time} minutes")

        time_spent_studying = int(input("Enter time spent studying: "))
        percentage_completed = time_spent_studying / total_study_time * 100
        # Over-completion
        if percentage_completed > 100:
            percentage_completed = 100
        print(f"You have completed {percentage_completed:.2f}% of your planned study time.")

        with open('.env', 'r') as fp:
            HF_API_KEY = fp.read().strip()

        client = InferenceClient(token=HF_API_KEY)
        # client = InferenceClient(token=HF_API_KEY,
        #                          model="https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct?inference_provider=hf-inference")
        prompt = """ 
        I have to prepare for my {subjects} exams. I've completed {completeness:.2f}% of my curriculum. My motivation should be: 
        """.format(
            subjects=','.join(subjects_dict.keys()),
            completeness=percentage_completed
        )

        # response = client.text_generation(
        # # response = client.chat.completions.create(
        #     prompt=prompt,
        #     # model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        #     model="meta-llama/Llama-3.1-8B-Instruct",
        #     temperature=0.01,
        #     max_new_tokens=50,
        #     seed=42,
        #     return_full_text=True,
        # )
        response = client.chat.completions.create(
            model="Qwen/Qwen3-Coder-480B-A35B-Instruct",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )
        print(response)


if __name__ == "__main__":
    main()
