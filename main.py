# from agents import Runner, set_tracing_disabled

# from my_agent.teacher_agent import assistant


# set_tracing_disabled(True)


# # input_text = "2 + 5 add kro aur jo be answer ay us ma multiply kro 20 jo be answer ay substract kr dou 10."
# # input_text = "hello"
# input_text = "2 + 4 = ??"


# res = Runner.run_sync(
#     starting_agent=assistant,
#     input=input_text
# )


# print("\n========== FINAL ANSWER ==========\n")
# print(res.final_output)


# handofffrom agents import Runner, set_tracing_disabled

# from my_agent.student_agents import triage_agent


# set_tracing_disabled(True)


# user_input = input("Student: ")


# result = Runner.run_sync(
#     starting_agent=triage_agent,
#     input=user_input
# )


# print("\n==============================")
# print("ANSWER")
# print("==============================\n")

# print(result.final_output)

# ! handoff
# from agents import Runner, set_tracing_disabled

# from my_agent.student_agents import triage_agent

# set_tracing_disabled(True)

# user_input = input("Student: ")

# result = Runner.run_sync(
#     starting_agent=triage_agent,
#     input=user_input
# )

# print("\n========== ROUTING ==========")
# print("Starting Agent:", triage_agent.name)
# print("Final Agent:", result.last_agent.name)

# print("\n========== FINAL ANSWER ==========")
# print(result.final_output)

#! context
# # main.py
# from agents import Runner, set_tracing_disabled

# from my_agent.teacher_agent import assistant

# from data.data_schema import UserContext

# set_tracing_disabled(True)

# input_text = input("Student: ")


# # context_user = ["Bilal", "Ratan lal"]
# # context_user = "bilal"
# context_user = {"name": "Bilal Jutt", "age": 22, "role": "teacher"}


# user = UserContext(
#     name="Bilal",
#     age=20,
#     role="Student"
# )
# result = Runner.run_sync(
#     starting_agent=assistant,
#     input=input_text,
#     context=user

# )
# print("\n========== ROUTING ==========")
# print("Starting Agent:", orchestrator_agent.name)
# print("Final Agent:", result.last_agent.name)


# print("\n========== FINAL ANSWER ==========\n")
# print(result.final_output)


# # ! session
# # main.py
# from agents import Runner, set_tracing_disabled, SQLiteSession

# from my_agent.teacher_agent import assistant

# from data.data_schema import UserContext

# set_tracing_disabled(True)
# session = SQLiteSession("conversation_123","conversation.db")


# while True:
#     input_text = input("\nwrite prompt here: ")

#     if input_text == "exit":
#         break

#     result = Runner.run_sync(
#         starting_agent=assistant,
#         input=input_text,
#         session=session

#     )
#     print(result.final_output)


# ! guardrails
# main.py
# from agents import (
#     InputGuardrailTripwireTriggered,
#     OutputGuardrailTripwireTriggered,
#     Runner,
#     set_tracing_disabled,
# )

# from my_agent.my_agents import hotel_assistant


# set_tracing_disabled(True)

# input_text = input("\nWrite prompt here: ")

# try:

#     result = Runner.run_sync(
#         starting_agent=hotel_assistant,
#         input=input_text,
#     )

#     print("\nFINAL ANSWER:")
#     print(result.final_output)


# except InputGuardrailTripwireTriggered as e:

#     print("\n🚨 INPUT GUARDRAIL TRIGGERED!")
#     print("This question is not related to Hotel Sannata.")
#     print(e)


# except OutputGuardrailTripwireTriggered as e:

#     print("\n🚨 OUTPUT GUARDRAIL TRIGGERED!")
#     print("The generated answer contains restricted account/tax information.")
#     print(e)


# from agents import (
#     InputGuardrailTripwireTriggered,
#     OutputGuardrailTripwireTriggered,
#     Runner,
#     set_tracing_disabled,
# )

# from my_agent.my_agents import hotel_assistant


# set_tracing_disabled(True)


# while True:

#     input_text = input("\nWrite prompt here: ")

#     if input_text.lower() == "exit":
#         break

#     try:

#         result = Runner.run_sync(
#             starting_agent=hotel_assistant,
#             input=input_text,
#         )

#         print("\nFINAL ANSWER:")
#         print(result.final_output)

#     except InputGuardrailTripwireTriggered as e:

#         print("\nINPUT GUARDRAIL TRIGGERED!")
#         print("This question is not related to Hotel Sannata.")
#         print(e)

#     except OutputGuardrailTripwireTriggered as e:

#         print("\nOUTPUT GUARDRAIL TRIGGERED!")
#         print("The generated answer contains restricted account/tax information.")
#         print(e)

#     except Exception as e:

#         print("\nERROR:")
#         print(e)


# runner


from agents import (
    Runner,
    set_tracing_disabled,
    ItemHelpers
)
from my_agent.teacher_agent import assistant
import asyncio
from openai.types.responses import ResponseTextDeltaEvent

set_tracing_disabled(True)

# run
# async def main():
#     res = await Runner.run(
#         starting_agent=assistant,
#         input="hello"
#     )
#     print("==== Final Output =====")
#     print(res.final_output)

# asyncio.run(main())


# run_stream
async def main():

    result = Runner.run_streamed(
        starting_agent=assistant,
        input="2 + 2 = ?"
    )

    async for event in result.stream_events():

        # if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
        # print("Current Agent:", event.new_agent.name)
        # print("Type:", event)
        # print(event.data.delta)
        # print(event.data)
        # print(event.data.delta,end="",flush=True)

        if event.type == "run_item_stream_event":
            # print(event)
            # if event.item.type == "handoff_output_item":
            #        print(event.item.source_agent)
            # if event.item.type == "handoff_call_item":
            #        print(event.item.agent)
            # if event.item.type == "tool_call_item":
            #        print(event.item)
            # if event.item.type == "tool_call_output_item":
            #        print(event.item.output)
            if event.item.type == "message_output_item":
                print(
                    f"-- Message output:\n {ItemHelpers.text_message_output(event.item)}")

    # print("\n========== FINAL ANSWER ==========")
    # print(result.final_output)


asyncio.run(main())
