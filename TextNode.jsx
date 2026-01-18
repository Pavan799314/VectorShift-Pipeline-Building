import { useState } from "react";
import BaseNode from "./BaseNode";

export default function TextNode() {
  const [text, setText] = useState("");

  const inputs =
    text.match(/{{\s*\w+\s*}}/g)?.map(v =>
      v.replace(/[{}]/g, "").trim()
    ) || [];

  return (
    <BaseNode title="Text" inputs={inputs} outputs={["out"]}>
      <textarea
        value={text}
        onChange={e => setText(e.target.value)}
        rows={text.split("\n").length}
      />
    </BaseNode>
  );
}
