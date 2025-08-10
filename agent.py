from langchain.chat_models import ChatOllama
from langchain.agents import Tool, initialize_agent
from langchain.agents.agent_types import AgentType
from prompts import PHYSICS_PROMPT
from tools import apply_kinematics, kinetic_energy

llm = ChatOllama(model="mistral")


def solve_physics(problem: str) -> str:
    prompt = PHYSICS_PROMPT.format(problem=problem)
    response = llm.invoke(prompt)
    return response.content

tools = [
    Tool(
        name="KinematicsTool",
        func=lambda _: str(apply_kinematics(0, 3, 5)),
        description="Use for uniform acceleration problems with u, a, t"
    ),
    Tool(
        name="KineticEnergyTool",
        func=lambda _: kinetic_energy(2, 3),
        description="Use to compute KE given mass and velocity"
    ),
    Tool(
        name="circularMotionTool",
        func=lambda _: circular_motion(2, 3, 5),
        description="Use to compute circular motion parameters like linear velocity and centripetal acceleration"
    ),
     Tool(
        name="GravitationalForceTool",
        func=lambda _: gravitational_force(5.97e24, 7.35e22, 3.84e8),
        description="Use to compute gravitational force between two masses"
    ),
    Tool(
        name="OhmsLawTool",
        func=lambda _: ohms_law(v=12, r=4),
        description="Use Ohm's law to find voltage, current or resistance"
    )
]

agent_executor = initialize_agent(
    tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True
)
