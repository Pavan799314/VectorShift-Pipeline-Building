export default function BaseNode({ title, inputs, outputs, children }) {
  return (
    <div>
      <h3>{title}</h3>
      <p>Inputs: {inputs.join(", ")}</p>
      <p>Outputs: {outputs.join(", ")}</p>
      {children}
    </div>
  );
}
