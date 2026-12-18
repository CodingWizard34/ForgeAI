from forgeai.documents import load_documents,chunks
from forgeai.intake import clarification_questions,infer_requirements
from forgeai.groundability import check_groundability
from forgeai.tools_registry import select_tools
from forgeai.retrieval import Retriever

def test_max_five_questions(): assert len(clarification_questions("Need an assistant",[]))<=5
def test_groundability(tmp_path):
 p=tmp_path/"a.txt"; p.write_text("Annual leave is 24 days.")
 d=load_documents(str(tmp_path)); r=infer_requirements("assistant for leave",d); assert check_groundability(r,d)["groundable"]
def test_tool_selection(tmp_path):
 (tmp_path/"x.csv").write_text("a,b\n1,2\n")
 d=load_documents(str(tmp_path)); r=infer_requirements("procurement price calculator",d); tools=select_tools(r,d); assert "csv_lookup" in tools and "calculator" in tools and "weather" not in tools
def test_retrieval(tmp_path):
 (tmp_path/"a.txt").write_text("Annual leave allowance is twenty four days per year.")
 d=load_documents(str(tmp_path)); rr=Retriever(chunks(d)); assert rr.search("annual leave days")
