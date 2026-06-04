<script>
import { onMount } from "svelte"
import { getDoctors, createAppointment } from "../lib/api"

let doctors = []

onMount(async () => {
    doctors = await getDoctors()
})

async function book(id) {
    await createAppointment({patient_id: 1, doctor_id: id})
    alert("done")
}
</script>

<h1>Doctors</h1>

{#each doctors as d}
<div>
    {d.username}
    <button on:click={() => book(d.id)}>Book</button>
</div>
{/each}
