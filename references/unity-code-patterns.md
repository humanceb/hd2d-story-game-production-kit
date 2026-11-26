# Unity code patterns

Use these as design patterns, not copy-and-paste architecture. Keep names and namespaces native to the new project.

## Saveable slice state

```csharp
[System.Serializable]
public sealed class SliceState {
    public string activeQuest = "intro";
    public int health = 30;
    public int stamina = 20;
    public bool receivedReward;
    public List<string> discoveries = new();
}
```

Store world-changing facts in saveable state, refresh scenes from state at load, and never make progress depend on a hidden live object.

## Interactables

```csharp
public interface IInteractable {
    string Id { get; }
    string Prompt { get; }
    bool CanUse(PlayerActor player);
    void Use(PlayerActor player);
}
```

Give every interactable an ID, range, prompt, and action. Test target selection, not only direct method calls.

## Combat animation

```csharp
enum AttackPhase { Idle, Windup, Active, Recovery }
```

An attack state needs frame timing, hit timing, cooldown, direction, and movement. If the fighter is 2D, put held weapons in readable character frames; a dropped weapon can use a separate world model.

## Bosses and moving mechanisms

Pair simple collision with a sprite/frame sequence: idle → wind-up → strike → recovery/vulnerability. Keep moving parts separate from static architecture so gameplay state can animate them without breaking collision.

## Deterministic checks

Support a seed or injected roll for tests. Test normal success/failure, critical high/low outcomes, save/reload, and a recoverable failure route. Failure changes the route or cost; it does not prevent completion.
