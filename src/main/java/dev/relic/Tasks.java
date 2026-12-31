package dev.relic;

import java.util.ArrayList;
import java.util.List;
import java.util.function.IntPredicate;

/** Tiny server-side scheduler for waves, clouds and delayed blasts. */
public final class Tasks {
    private static final class Task {
        final IntPredicate step;
        int age;
        Task(IntPredicate step) { this.step = step; }
    }

    private static final List<Task> ACTIVE = new ArrayList<>();

    /** The step gets its age in ticks and returns false when finished. */
    public static void add(IntPredicate step) {
        ACTIVE.add(new Task(step));
    }

    static void tick() {
        // Iterate a copy: a step may schedule further tasks.
        for (Task task : new ArrayList<>(ACTIVE)) {
            if (!task.step.test(task.age++)) ACTIVE.remove(task);
        }
    }

    static void clear() {
        ACTIVE.clear();
    }
}
