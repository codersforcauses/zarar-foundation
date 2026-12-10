"use client";

import { zodResolver } from "@hookform/resolvers/zod";
import { Controller, useForm } from "react-hook-form";
import * as z from "zod";

import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import {
  Field,
  FieldDescription,
  FieldError,
  FieldGroup,
  FieldLabel,
  FieldLegend,
  FieldSet,
} from "@/components/ui/field";
import { Input } from "@/components/ui/input";
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group";
import { Textarea } from "@/components/ui/textarea";

const requiredMessage = "This field is required.";

const schema = z.object({
  first_name: z.string().min(1, requiredMessage),
  last_name: z.string().min(1, requiredMessage),
  email: z.email("Must be a valid email address"),
  phone_number: z.number(),
  occupation: z.string(),
  skills: z.string(),
  availability: z.enum(["5-10", "10-15", "15-20", "20-25", "25+"]),
  volunteering: z.any(), // FIX
  privacy_policy: z.boolean(),
});

type FormValues = z.infer<typeof schema>;

export function VolunteerForm() {
  const form = useForm<z.infer<typeof schema>>({
    mode: "onChange",
    resolver: zodResolver(schema),
    defaultValues: {},
  });

  const onSubmit = (data: z.infer<typeof schema>) => {
    // Submit the form data
    console.log(data);
  };

  return (
    <div className="flex w-full max-w-5xl flex-col items-center gap-3 p-6">
      <h1 className="text-forest text-2xl font-bold">
        ZARAR FOUNDATION - VOLUNTEER FORM
      </h1>
      <p>
        Volunteer today and your application will be reviewed by an
        administrator!
      </p>
      <form
        onSubmit={form.handleSubmit(onSubmit)}
        className="flex w-full flex-col gap-6 rounded-xl border p-3 text-black"
      >
        <div className="flex w-full flex-row gap-3">
          <Controller
            name="first_name"
            control={form.control}
            render={({ field, fieldState }) => (
              <Field className="w-full" data-invalid={fieldState.invalid}>
                <FieldLabel htmlFor={field.name}>First Name</FieldLabel>
                <Input
                  {...field}
                  id={field.name}
                  aria-invalid={fieldState.invalid}
                />
                {fieldState.invalid && (
                  <FieldError errors={[fieldState.error]} />
                )}
              </Field>
            )}
          />
          <Controller
            name="last_name"
            control={form.control}
            render={({ field, fieldState }) => (
              <Field className="w-full" data-invalid={fieldState.invalid}>
                <FieldLabel htmlFor={field.name}>Last Name</FieldLabel>
                <Input
                  {...field}
                  id={field.name}
                  aria-invalid={fieldState.invalid}
                />
                {fieldState.invalid && (
                  <FieldError errors={[fieldState.error]} />
                )}
              </Field>
            )}
          />
        </div>
        <Controller
          name="email"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field className="w-full" data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor={field.name}>Email</FieldLabel>
              <Input
                {...field}
                id={field.name}
                aria-invalid={fieldState.invalid}
              />
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        <Controller
          name="phone_number"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field className="w-full" data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor={field.name}>Phone Number</FieldLabel>
              <Input
                {...field}
                id={field.name}
                aria-invalid={fieldState.invalid}
              />
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        <Controller
          name="occupation"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field className="w-full" data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor={field.name}>Occupation</FieldLabel>
              <Input
                {...field}
                id={field.name}
                aria-invalid={fieldState.invalid}
              />
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        <Controller
          name="skills"
          control={form.control}
          render={({ field, fieldState }) => (
            <Field className="w-full" data-invalid={fieldState.invalid}>
              <FieldLabel htmlFor={field.name}>Skills</FieldLabel>
              <FieldDescription>
                Please briefly describe your skills (in less than 250 words).
              </FieldDescription>
              <Textarea
                {...field}
                id={field.name}
                aria-invalid={fieldState.invalid}
              />
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </Field>
          )}
        />
        <Controller
          name="availability"
          control={form.control}
          render={({ field, fieldState }) => (
            <FieldSet>
              <FieldLegend variant="label">Availability</FieldLegend>
              <FieldDescription>
                How many hours per week are you available to volunteer?
              </FieldDescription>
              <RadioGroup
                name={field.name}
                value={field.value}
                onValueChange={field.onChange}
                className="gap-3"
              >
                <Field orientation="horizontal">
                  <RadioGroupItem id="5-10" value="5-10" />
                  <FieldLabel htmlFor="5-10" className="font-normal">
                    5-10 hours
                  </FieldLabel>
                </Field>
                <Field orientation="horizontal">
                  <RadioGroupItem id="10-15" value="10-15" />
                  <FieldLabel htmlFor="10-15" className="font-normal">
                    10-15 hours
                  </FieldLabel>
                </Field>
                <Field orientation="horizontal">
                  <RadioGroupItem id="15-20" value="15-20" />
                  <FieldLabel htmlFor="15-20" className="font-normal">
                    15-20 hours
                  </FieldLabel>
                </Field>
                <Field orientation="horizontal">
                  <RadioGroupItem id="20-25" value="20-25" />
                  <FieldLabel htmlFor="20-25" className="font-normal">
                    20-25 hours
                  </FieldLabel>
                </Field>
                <Field orientation="horizontal">
                  <RadioGroupItem id="25+" value="25+" />
                  <FieldLabel htmlFor="25+" className="font-normal">
                    25+ hours
                  </FieldLabel>
                </Field>
              </RadioGroup>
              {fieldState.invalid && <FieldError errors={[fieldState.error]} />}
            </FieldSet>
          )}
        />

        {/* TODO: ADD TO REACT HOOK FORM */}
        <FieldSet className="gap-3">
          <FieldLegend variant="label">Volunteering</FieldLegend>
          <FieldDescription>
            Which of the following are you interested in volunteering?
          </FieldDescription>
          <Field orientation="horizontal">
            <Checkbox id="fundraising" />
            <FieldLabel htmlFor="fundraising" className="font-normal">
              Fundraising
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="programs" />
            <FieldLabel htmlFor="programs" className="font-normal">
              Programs
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="office_support" />
            <FieldLabel htmlFor="office_support" className="font-normal">
              Office Support
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="raise_awareness" />
            <FieldLabel htmlFor="raise_awareness" className="font-normal">
              Raise Awareness
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="marketing" />
            <FieldLabel htmlFor="marketing" className="font-normal">
              Marketing
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="other" />
            <FieldLabel htmlFor="other" className="font-normal">
              Other
            </FieldLabel>
          </Field>
        </FieldSet>

        {/* TODO: MAKE THIS PART OF THE HOOK FORM */}
        <Field orientation="horizontal" className="w-fit">
          <FieldLabel>I agree to the privacy policy</FieldLabel>
          <Checkbox id="terms_and_conditions" />
        </Field>

        <Button type="submit">Submit</Button>
      </form>
    </div>
  );
}
