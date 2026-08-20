import argparse,json
from pathlib import Path
def apply(events):
 state={}
 for event in events:
  key=event["after"].get("order_id") if event.get("after") else event["before"]["order_id"]
  if event["op"]=="d": state.pop(key,None)
  else: state[key]=event["after"]
 return state
def run(input_path,output_path):
 events=[json.loads(x) for x in Path(input_path).read_text().splitlines()]; out=Path(output_path);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(apply(events),indent=2))
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--input",required=True);p.add_argument("--output",required=True);run(**vars(p.parse_args()))
